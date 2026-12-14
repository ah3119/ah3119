package fr.famille.monfrancais;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Bundle;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;
import android.webkit.JavascriptInterface;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import org.json.JSONObject;

import java.util.Locale;

/**
 * Affiche la page web embarquée (assets/index.html) et lui fournit la voix
 * française du téléphone : le WebView d'Android n'a pas de synthèse vocale.
 */
public class MainActivity extends Activity implements TextToSpeech.OnInitListener {

    private WebView web;
    private TextToSpeech tts;
    /** 0 = en chargement, 1 = prête, -1 = pas de voix française, -2 = pas de moteur. */
    private volatile int ttsState = 0;
    private String pendingText, pendingId;
    private float pendingRate = 1f;

    @Override
    protected void onCreate(Bundle saved) {
        super.onCreate(saved);
        web = new WebView(this);
        web.setBackgroundColor(Color.WHITE);
        setContentView(web);

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);

        web.addJavascriptInterface(new Bridge(), "AndroidTTS");
        web.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView v, String url) {
                return openOutside(Uri.parse(url));
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                return openOutside(r.getUrl());
            }
        });

        if (saved != null) web.restoreState(saved);
        else web.loadUrl("file:///android_asset/index.html");

        tts = new TextToSpeech(this, this);
    }

    /** Les liens tel: ouvrent le composeur, les liens web le navigateur ; le reste reste dans l'appli. */
    private boolean openOutside(Uri u) {
        String scheme = u.getScheme();
        if (scheme == null || "file".equals(scheme) || "about".equals(scheme)) return false;
        try {
            if ("tel".equals(scheme)) startActivity(new Intent(Intent.ACTION_DIAL, u));
            else startActivity(new Intent(Intent.ACTION_VIEW, u));
        } catch (Exception ignored) {
        }
        return true;
    }

    @Override
    public void onInit(int status) {
        if (status != TextToSpeech.SUCCESS) {
            ttsState = -2;
            return;
        }
        int r = tts.setLanguage(Locale.FRANCE);
        if (r == TextToSpeech.LANG_MISSING_DATA || r == TextToSpeech.LANG_NOT_SUPPORTED) {
            r = tts.setLanguage(Locale.FRENCH);
        }
        tts.setOnUtteranceProgressListener(new UtteranceProgressListener() {
            @Override public void onStart(String id) { }
            @Override public void onDone(String id) { notifyDone(id); }
            @Override public void onError(String id) { notifyDone(id); }
            @Override public void onStop(String id, boolean interrupted) { notifyDone(id); }
        });
        ttsState = (r == TextToSpeech.LANG_MISSING_DATA || r == TextToSpeech.LANG_NOT_SUPPORTED) ? -1 : 1;
        if (ttsState == 1 && pendingText != null) {
            doSpeak(pendingText, pendingRate, pendingId);
        } else if (pendingId != null) {
            notifyDone(pendingId);
        }
        pendingText = null;
        pendingId = null;
    }

    private void doSpeak(String text, float rate, String id) {
        tts.setSpeechRate(rate);
        tts.speak(text, TextToSpeech.QUEUE_FLUSH, new Bundle(), id);
    }

    private void notifyDone(final String id) {
        if (id == null) return;
        runOnUiThread(new Runnable() {
            @Override public void run() {
                if (web != null) web.evaluateJavascript("window.__ttsDone&&window.__ttsDone(" + JSONObject.quote(id) + ")", null);
            }
        });
    }

    /** Fonctions appelées depuis la page : window.AndroidTTS.speak(...), etc. */
    private class Bridge {
        @JavascriptInterface
        public int status() {
            return ttsState;
        }

        @JavascriptInterface
        public void speak(String text, float rate, String id) {
            if (ttsState == 1) {
                doSpeak(text, rate, id);
            } else if (ttsState == 0) {
                pendingText = text;
                pendingRate = rate;
                pendingId = id;
            } else {
                notifyDone(id);
            }
        }

        @JavascriptInterface
        public void stop() {
            if (tts != null) tts.stop();
        }

        @JavascriptInterface
        public void openSettings() {
            runOnUiThread(new Runnable() {
                @Override public void run() {
                    try {
                        startActivity(new Intent("com.android.settings.TTS_SETTINGS"));
                    } catch (Exception e) {
                        try {
                            startActivity(new Intent(TextToSpeech.Engine.ACTION_INSTALL_TTS_DATA));
                        } catch (Exception ignored) {
                        }
                    }
                }
            });
        }
    }

    @Override
    protected void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        web.saveState(out);
    }

    @Override
    public void onBackPressed() {
        if (web.canGoBack()) web.goBack();
        else super.onBackPressed();
    }

    @Override
    protected void onPause() {
        super.onPause();
        if (tts != null) tts.stop();
        web.onPause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        web.onResume();
    }

    @Override
    protected void onDestroy() {
        if (tts != null) tts.shutdown();
        if (web != null) web.destroy();
        super.onDestroy();
    }
}
