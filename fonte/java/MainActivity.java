package br.idiomasdomundo.offline;

import android.app.Activity;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.speech.tts.TextToSpeech;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;
import java.util.Locale;
import java.io.BufferedReader;
import java.io.InputStreamReader;

public class MainActivity extends Activity {
  private WebView web;
  private TextToSpeech tts;
  private volatile boolean ready;
  private boolean checked;
  private static final String BASE = "https://raw.githubusercontent.com/enfalexmattos-blip/idiomas-app/main/";
  private static final String START = "file:///android_asset/index.html";
  private Updater updater;
  private long started;

  @Override protected void onCreate(Bundle state) {
    super.onCreate(state);
    tts = new TextToSpeech(this, new TextToSpeech.OnInitListener() {
      @Override public void onInit(int status) { ready = status == TextToSpeech.SUCCESS; }
    });
    web = new WebView(this);
    WebSettings s = web.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setAllowFileAccess(true);
    web.addJavascriptInterface(new Voice(), "AndroidTTS");
    web.setWebChromeClient(new WebChromeClient());
    web.setWebViewClient(new WebViewClient() {
      @Override public boolean shouldOverrideUrlLoading(WebView v, String url) {
        if (url.startsWith("file:///android_asset/")) return false;
        if (url.startsWith("https://")) {
          try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url))); } catch (Exception e) { }
        }
        return true;
      }
      @Override public void onPageFinished(WebView v, String url) { if (!checked) { checked = true; checkUpdate(); ApkUpdater.check(MainActivity.this, BASE); } }
    });
    updater = new Updater(BASE, getFilesDir(), bundledVersion());
    web.addJavascriptInterface(new App(), "AndroidApp");
    setContentView(web);
    openApp();
  }

  private void toast(final String m) {
    runOnUiThread(new Runnable() {
      @Override public void run() { Toast.makeText(MainActivity.this, m, Toast.LENGTH_LONG).show(); }
    });
  }

  private void openApp() {
    started = System.currentTimeMillis();
    String html = updater.load();
    if (html == null) web.loadUrl(START);
    else web.loadDataWithBaseURL(START, html, "text/html", "utf-8", START);
  }

  private void checkUpdate() {
    new Thread(new Runnable() {
      @Override public void run() {
        if (!updater.check()) return;
        runOnUiThread(new Runnable() {
          @Override public void run() {
            if (System.currentTimeMillis() - started < 8000) openApp();
            else toast("Atualização baixada. Feche e abra o app para usar.");
          }
        });
      }
    }).start();
  }

  private int bundledVersion() {
    try {
      BufferedReader r = new BufferedReader(new InputStreamReader(getAssets().open("version.txt")));
      try { return Integer.parseInt(r.readLine().trim()); } finally { r.close(); }
    } catch (Exception e) { return 0; }
  }

  private class App {
    @JavascriptInterface public void ok() { updater.ok(); }
    @JavascriptInterface public String versao() {
      try { return getPackageManager().getPackageInfo(getPackageName(), 0).versionName; } catch (Exception e) { return ""; }
    }
  }

  private class Voice {
    @JavascriptInterface public void speak(String text, String lang, float rate) {
      if (!ready) { toast("A voz do aparelho ainda não está pronta. Tente de novo."); return; }
      int r = tts.setLanguage(Locale.forLanguageTag(lang));
      if (r == TextToSpeech.LANG_MISSING_DATA || r == TextToSpeech.LANG_NOT_SUPPORTED) {
        toast("Este aparelho não tem voz instalada para este idioma.");
        return;
      }
      tts.setSpeechRate(rate);
      tts.speak(text, TextToSpeech.QUEUE_FLUSH, null, "idm");
    }
  }

  @Override public void onBackPressed() {
    web.evaluateJavascript("(function(){if(typeof view!=='undefined'&&course&&view!=='hoje'){view='hoje';curItem=null;quiz=null;render();return true}return false})()",
      new ValueCallback<String>() {
        @Override public void onReceiveValue(String v) { if (!"true".equals(v)) finish(); }
      });
  }

  @Override protected void onDestroy() {
    if (tts != null) tts.shutdown();
    super.onDestroy();
  }
}
