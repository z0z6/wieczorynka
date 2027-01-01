package pl.z0z6.wieczorynka;

import android.app.Activity;
import android.os.Build;
import android.os.Bundle;
import android.view.InputDevice;
import android.view.KeyEvent;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import androidx.webkit.WebViewAssetLoader;

/** Pełnoekranowy WebView. Pliki gry są w paczce; adres https jest lokalny, ale daje bezpieczny kontekst wymagany przez pady. */
public class MainActivity extends Activity {
    private static final String START = "https://appassets.androidplatform.net/assets/index.html";
    private WebView web;

    @Override protected void onCreate(Bundle stan) {
        super.onCreate(stan);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        web = new WebView(this);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        s.setGeolocationEnabled(false);
        s.setTextZoom(100);
        s.setUserAgentString(s.getUserAgentString() + " WieczorynkaAndroid");
        final WebViewAssetLoader pliki = new WebViewAssetLoader.Builder().addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this)).build();
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView w, WebResourceRequest r) { return pliki.shouldInterceptRequest(r.getUrl()); }
            @Override public boolean shouldOverrideUrlLoading(WebView w, WebResourceRequest r) { return !"appassets.androidplatform.net".equals(r.getUrl().getHost()); }
        });
        web.setBackgroundColor(0xFF0F2D28);
        setContentView(web);
        web.requestFocus();
        if (Build.VERSION.SDK_INT >= 33) getOnBackInvokedDispatcher().registerOnBackInvokedCallback(0, this::wstecz);
        web.loadUrl(START);
    }

    /** „Wstecz” w grze: walka przechodzi w pauzę, ekran wraca o jeden, a z menu głównego aplikacja się chowa. */
    private void wstecz() {
        web.evaluateJavascript("(function(){if(!window.__G||__G.screen==='menu')return 'koniec';if(__G.screen==='fight')__ui.pause();else __ui.back();return 'ok'})()", w -> { if (w != null && w.contains("koniec")) moveTaskToBack(true); });
    }
    @SuppressWarnings("deprecation") @Override public void onBackPressed() { wstecz(); }

    // System zamienia B na padzie w „wstecz”; taki dodatkowy klawisz pomijamy, bo gra czyta pada sama.
    @Override public boolean dispatchKeyEvent(KeyEvent e) {
        boolean pad = (e.getSource() & InputDevice.SOURCE_GAMEPAD) == InputDevice.SOURCE_GAMEPAD;
        if (pad && (e.getFlags() & KeyEvent.FLAG_FALLBACK) != 0) return true;
        return super.dispatchKeyEvent(e);
    }
    @Override public void onWindowFocusChanged(boolean f) { super.onWindowFocusChanged(f); if (f) pelny(); }
    @SuppressWarnings("deprecation") private void pelny() {
        if (Build.VERSION.SDK_INT >= 30) { getWindow().setDecorFitsSystemWindows(false); WindowInsetsController c = getWindow().getInsetsController(); if (c != null) { c.hide(WindowInsets.Type.systemBars()); c.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE); } }
        else getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }
    @Override protected void onPause() { web.evaluateJavascript("if(window.__G&&__G.screen==='fight')__ui.pause()", null); web.onPause(); super.onPause(); }
    @Override protected void onResume() { super.onResume(); web.onResume(); web.requestFocus(); }
    @Override protected void onDestroy() { web.destroy(); super.onDestroy(); }
}
