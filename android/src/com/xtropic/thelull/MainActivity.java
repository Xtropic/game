package com.xtropic.thelull;

import android.app.Activity;
import android.content.res.AssetManager;
import android.graphics.Color;
import android.net.Uri;
import android.os.Bundle;
import android.view.View;
import android.view.Window;
import android.view.WindowManager;
import android.webkit.ValueCallback;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import java.io.IOException;
import java.io.InputStream;
import java.util.HashMap;
import java.util.Map;

/**
 * The Lull on Android: one full-screen WebView playing the web build, which ships inside the app under assets/www.
 * Files are served from https://appassets.androidplatform.net/ (a name reserved for apps to serve their own
 * files), so ES modules, fetch() and localStorage behave exactly as on the web, and saves stay in the app's own
 * storage between launches. Nothing is downloaded: the game plays offline.
 */
public class MainActivity extends Activity {
    static final String HOST = "appassets.androidplatform.net";
    static final String START = "https://" + HOST + "/index.html";

    private WebView web;

    @Override
    protected void onCreate(Bundle saved) {
        super.onCreate(saved);
        Window w = getWindow();
        w.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON | WindowManager.LayoutParams.FLAG_FULLSCREEN);
        useNotch(w);

        web = new WebView(this);
        web.setBackgroundColor(Color.BLACK);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setTextZoom(100);
        s.setSupportZoom(false);
        s.setBuiltInZoomControls(false);
        s.setCacheMode(WebSettings.LOAD_NO_CACHE);
        web.setWebViewClient(new Assets(getAssets()));
        setContentView(web);
        immersive();

        if (saved != null) web.restoreState(saved);
        if (web.getUrl() == null) web.loadUrl(START);
    }

    /** Draw under a phone's camera notch rather than leaving a black bar (Android 9+; the field is set by name). */
    private static void useNotch(Window w) {
        try {
            WindowManager.LayoutParams lp = w.getAttributes();
            lp.getClass().getField("layoutInDisplayCutoutMode").setInt(lp, 1 /* SHORT_EDGES */);
            w.setAttributes(lp);
        } catch (Exception ignored) { /* older Android: no notch handling */ }
    }

    @SuppressWarnings("deprecation")
    private void immersive() {
        getWindow().getDecorView().setSystemUiVisibility(
            View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }

    @Override
    public void onWindowFocusChanged(boolean focus) {
        super.onWindowFocusChanged(focus);
        if (focus) immersive();
    }

    /** Back works like the game's own Back (Esc). The game always has somewhere to go back to, so Home leaves it. */
    @Override
    public void onBackPressed() {
        web.evaluateJavascript("window.lullBack ? (window.lullBack(), 1) : 0", new ValueCallback<String>() {
            @Override public void onReceiveValue(String v) { if (!"1".equals(v)) moveTaskToBack(true); }
        });
    }

    @Override
    protected void onPause() {
        // silence music and voices while the app is in the background, then stop the page's clock
        web.evaluateJavascript("window.lullPause && window.lullPause(true)", null);
        web.onPause();
        web.pauseTimers();
        super.onPause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        web.resumeTimers();
        web.onResume();
        web.evaluateJavascript("window.lullPause && window.lullPause(false)", null);
        immersive();
    }

    @Override
    protected void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        web.saveState(out);
    }

    @Override
    protected void onDestroy() {
        if (web != null) { web.destroy(); web = null; }
        super.onDestroy();
    }

    /** Serves assets/www/<path> for https://appassets.androidplatform.net/<path>; nothing else is ever loaded. */
    static final class Assets extends WebViewClient {
        private static final Map<String, String> TYPES = new HashMap<String, String>();
        static {
            TYPES.put("html", "text/html"); TYPES.put("js", "text/javascript"); TYPES.put("mjs", "text/javascript");
            TYPES.put("css", "text/css"); TYPES.put("json", "application/json"); TYPES.put("txt", "text/plain");
            TYPES.put("svg", "image/svg+xml"); TYPES.put("png", "image/png"); TYPES.put("jpg", "image/jpeg");
            TYPES.put("jpeg", "image/jpeg"); TYPES.put("webp", "image/webp"); TYPES.put("gif", "image/gif");
            TYPES.put("mp3", "audio/mpeg"); TYPES.put("ogg", "audio/ogg"); TYPES.put("wav", "audio/wav");
            TYPES.put("wasm", "application/wasm"); TYPES.put("woff2", "font/woff2"); TYPES.put("glb", "model/gltf-binary");
        }
        private final AssetManager assets;
        Assets(AssetManager assets) { this.assets = assets; }

        @Override
        public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest req) {
            Uri u = req.getUrl();
            if (!HOST.equals(u.getHost())) return notFound(); // offline game: block anything from outside the app
            String path = u.getPath();
            if (path == null || path.equals("/") || path.isEmpty()) path = "/index.html";
            path = Uri.decode(path).replace("..", "");
            String ext = path.substring(path.lastIndexOf('.') + 1).toLowerCase();
            String type = TYPES.containsKey(ext) ? TYPES.get(ext) : "application/octet-stream";
            try {
                InputStream in = assets.open("www" + path, AssetManager.ACCESS_STREAMING);
                Map<String, String> h = new HashMap<String, String>();
                h.put("Cache-Control", "no-cache");
                h.put("Access-Control-Allow-Origin", "*");
                String charset = type.startsWith("text/") || type.equals("application/json") || type.endsWith("+xml") ? "utf-8" : null;
                return new WebResourceResponse(type, charset, 200, "OK", h, in);
            } catch (IOException missing) {
                return notFound();
            }
        }

        private static WebResourceResponse notFound() {
            return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", new HashMap<String, String>(), new java.io.ByteArrayInputStream(new byte[0]));
        }

        @Override
        @SuppressWarnings("deprecation")
        public boolean shouldOverrideUrlLoading(WebView view, String url) {
            return !HOST.equals(Uri.parse(url).getHost()); // stay inside the game
        }
    }
}
