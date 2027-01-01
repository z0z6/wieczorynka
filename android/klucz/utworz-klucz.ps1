# Tworzy Twój prywatny klucz podpisu aplikacji na Androida. Działa na czystym Windows 10 i 11, niczego nie instaluje i niczego nie wysyła.
# Uruchomienie: kliknij plik prawym przyciskiem i wybierz „Uruchom w programie PowerShell”.
param([string]$Folder = (Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Klucz - Ostatnia dobranocka'), [switch]$BezPytan)
$ErrorActionPreference = 'Stop'
$plik = Join-Path $Folder 'klucz-dobranocka.p12'; $plikHasla = Join-Path $Folder 'haslo.txt'; $strona = 'https://github.com/z0z6/wieczorynka/settings/secrets/actions/new'
function Pauza($tekst) { if (-not $BezPytan) { Read-Host $tekst | Out-Null } }

if (Test-Path $plik) {
  Write-Host "Klucz już istnieje: $plik" -ForegroundColor Yellow
  Write-Host 'Nie tworzę nowego, bo zmiana klucza odcina dotychczasowych graczy od aktualizacji. Użyję tego, który jest.'
  $haslo = (Get-Content $plikHasla -Raw).Trim()
} else {
  New-Item -ItemType Directory -Force $Folder | Out-Null
  $b = New-Object byte[] 24; $r = [Security.Cryptography.RandomNumberGenerator]::Create(); $r.GetBytes($b); $haslo = ([BitConverter]::ToString($b) -replace '-', '').ToLower()
  Write-Host 'Tworzę klucz, to może potrwać kilkanaście sekund...'
  $c = New-SelfSignedCertificate -Type Custom -Subject 'CN=Ostatnia dobranocka' -KeyAlgorithm RSA -KeyLength 4096 -HashAlgorithm SHA256 -KeyUsage DigitalSignature -KeyExportPolicy Exportable -NotAfter (Get-Date).AddYears(40) -CertStoreLocation 'Cert:\CurrentUser\My'
  try { Export-PfxCertificate -Cert $c -FilePath $plik -Password (ConvertTo-SecureString $haslo -AsPlainText -Force) | Out-Null }
  finally { Remove-Item -Path "Cert:\CurrentUser\My\$($c.Thumbprint)" -DeleteKey }   # kopia w magazynie Windows nie jest potrzebna
  Set-Content -Path $plikHasla -Value $haslo -Encoding ascii
  Write-Host 'Klucz gotowy.' -ForegroundColor Green
}
$dane = [Convert]::ToBase64String([IO.File]::ReadAllBytes($plik))
if ($BezPytan) { return }

Write-Host "`nTeraz dwa wpisy na GitHubie. Otworzy się strona „New secret”; w razie potrzeby zaloguj się.`n"
Set-Clipboard $dane; Start-Process $strona
Write-Host '1. W polu Name wpisz:    KLUCZ_BASE64' -ForegroundColor Cyan
Write-Host '   W polu Secret wklej (Ctrl+V), klucz jest już w schowku. Kliknij „Add secret”.'
Pauza "`nGdy zapisane, naciśnij tu Enter"
Set-Clipboard $haslo; Start-Process $strona
Write-Host "`n2. W polu Name wpisz:    KLUCZ_HASLO" -ForegroundColor Cyan
Write-Host '   W polu Secret wklej (Ctrl+V), hasło jest już w schowku. Kliknij „Add secret”.'
Pauza "`nGdy zapisane, naciśnij tu Enter"
Set-Clipboard ' '
Write-Host "`nGotowe. Skopiuj teraz cały folder na pendrive albo w inne bezpieczne miejsce:" -ForegroundColor Green
Write-Host "  $Folder"
Write-Host 'Bez tego klucza nie da się wydać aktualizacji. Nikomu go nie wysyłaj i nie wklejaj na czacie.'
Start-Process $Folder
Pauza "`nEnter zamyka okno"
