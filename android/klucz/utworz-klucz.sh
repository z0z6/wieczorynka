#!/usr/bin/env bash
# Tworzy Twój prywatny klucz podpisu aplikacji na Androida (Linux, macOS). Potrzebuje tylko openssl; niczego nie wysyła.
# Uruchomienie: bash utworz-klucz.sh
set -euo pipefail; umask 077
FOLDER="${1:-$HOME/Klucz - Ostatnia dobranocka}"; P="$FOLDER/klucz-dobranocka.p12"; H="$FOLDER/haslo.txt"; B="$FOLDER/KLUCZ_BASE64.txt"
command -v openssl >/dev/null || { echo 'Brakuje programu openssl. Zainstaluj go i uruchom skrypt ponownie.'; exit 1; }
mkdir -p "$FOLDER"
if [ -e "$P" ]; then echo "Klucz już istnieje: $P"; echo 'Nie tworzę nowego, bo zmiana klucza odcina dotychczasowych graczy od aktualizacji.'
else
  T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT; HASLO="$(openssl rand -hex 24)"; export HASLO
  openssl req -x509 -newkey rsa:4096 -sha256 -days 14600 -nodes -subj '/CN=Ostatnia dobranocka' -keyout "$T/k.pem" -out "$T/c.pem" 2>/dev/null
  openssl pkcs12 -export -name dobranocka -inkey "$T/k.pem" -in "$T/c.pem" -out "$T/k.p12" -passout env:HASLO
  printf '%s\n' "$HASLO" > "$H"; mv "$T/k.p12" "$P"; echo 'Klucz gotowy.'
fi
openssl base64 -A -in "$P" > "$B"
cat <<K

Teraz dwa wpisy na GitHubie: https://github.com/z0z6/wieczorynka/settings/secrets/actions/new
  1. Name: KLUCZ_BASE64   Secret: cała zawartość pliku KLUCZ_BASE64.txt
  2. Name: KLUCZ_HASLO    Secret: cała zawartość pliku haslo.txt

Pliki są w folderze: $FOLDER
Skopiuj go na pendrive albo w inne bezpieczne miejsce. Bez tego klucza nie da się wydać aktualizacji. Nikomu go nie wysyłaj i nie wklejaj na czacie.
K
