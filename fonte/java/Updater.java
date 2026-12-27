package br.idiomasdomundo.offline;

import java.io.*;
import java.net.URL;
import java.net.URLConnection;
import java.security.MessageDigest;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Baixa o app do GitHub, confere a integridade e volta à versão anterior se ela não abrir. */
final class Updater {
  private final String base;
  private final File dir;
  private final int bundled;

  Updater(String base, File dir, int bundled) { this.base = base; this.dir = dir; this.bundled = bundled; }

  private int num(String name) {
    try { return Integer.parseInt(read(new File(dir, name)).trim()); } catch (Exception e) { return 0; }
  }

  private void put(String name, byte[] data) throws IOException {
    File tmp = new File(dir, name + ".tmp");
    FileOutputStream out = new FileOutputStream(tmp);
    try { out.write(data); } finally { out.close(); }
    if (!tmp.renameTo(new File(dir, name))) throw new IOException("não foi possível gravar " + name);
  }

  private void putNum(String name, int v) {
    try { put(name, String.valueOf(v).getBytes("UTF-8")); } catch (IOException e) { }
  }

  /** HTML baixado a usar, ou null para usar o que veio no APK. */
  synchronized String load() {
    int v = num("app.v");
    File html = new File(dir, "app.html");
    if (v <= bundled || !html.exists()) return null;
    int tries = num("app.tries");
    if (tries >= 3) {
      putNum("app.bad", v);
      html.delete();
      return null;
    }
    putNum("app.tries", tries + 1);
    try { return read(html); } catch (IOException e) { return null; }
  }

  synchronized void ok() { putNum("app.tries", 0); }

  /** true se uma versão nova foi baixada e gravada. */
  boolean check() {
    try {
      String info = new String(fetch(base + "version.json"), "UTF-8");
      Matcher v = Pattern.compile("\"v\"\\s*:\\s*(\\d+)").matcher(info);
      Matcher h = Pattern.compile("\"sha256\"\\s*:\\s*\"([0-9a-f]{64})\"").matcher(info);
      if (!v.find() || !h.find()) return false;
      int nv = Integer.parseInt(v.group(1));
      if (nv <= Math.max(bundled, num("app.v")) || nv == num("app.bad")) return false;
      byte[] data = fetch(base + "app.html");
      StringBuilder hex = new StringBuilder();
      for (byte b : MessageDigest.getInstance("SHA-256").digest(data)) hex.append(String.format("%02x", b & 255));
      if (!hex.toString().equals(h.group(1))) return false;
      synchronized (this) {
        put("app.html", data);
        putNum("app.v", nv);
        putNum("app.tries", 0);
      }
      return true;
    } catch (Exception e) {
      return false;
    }
  }

  private static byte[] fetch(String url) throws IOException {
    URLConnection c = new URL(url).openConnection();
    c.setConnectTimeout(10000);
    c.setReadTimeout(30000);
    c.setUseCaches(false);
    InputStream in = c.getInputStream();
    try { return bytes(in); } finally { in.close(); }
  }

  private static byte[] bytes(InputStream in) throws IOException {
    ByteArrayOutputStream out = new ByteArrayOutputStream();
    byte[] b = new byte[16384];
    int n;
    while ((n = in.read(b)) > 0) {
      out.write(b, 0, n);
      if (out.size() > 20000000) throw new IOException("arquivo grande demais");
    }
    return out.toByteArray();
  }

  static String read(File f) throws IOException {
    FileInputStream in = new FileInputStream(f);
    try { return new String(bytes(in), "UTF-8"); } finally { in.close(); }
  }
}
