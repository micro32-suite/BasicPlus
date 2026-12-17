package com.mycompany.bpide;

import java.awt.Component;
import java.awt.Container;
import java.awt.Frame;
import java.awt.Point;
import java.awt.Rectangle;
import java.awt.Window;
import java.awt.event.WindowEvent;
import java.io.IOException;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardOpenOption;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.concurrent.Callable;
import java.util.concurrent.CompletableFuture;
import javax.swing.AbstractButton;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JTabbedPane;
import javax.swing.JTextArea;
import javax.swing.SwingUtilities;

/**
 * Las escenas de las capturas del IDE para los docs (V9 #1005): el IDE de verdad (su propio main) y, por un fichero de
 * órdenes, lo que haría la persona, por los comandos del IDE (los de sus botones y menús). Lo lanza
 * {@code scripts/capturas_ide/capturas.py}, que lo compila contra el jar del IDE; las capturas, desde fuera
 * ({@code ventanas.ps1}).
 *
 * <pre>java -Duser.home=… -Duser.language=es -cp BpIde-X.jar;clases com.mycompany.bpide.Escenas
 *      &lt;órdenes&gt; &lt;respuestas&gt;</pre>
 *
 * Cada orden, una línea «n orden» que se añade al fichero de órdenes; cada respuesta, una línea «n bien …» o «n MAL …»
 * en el de respuestas (al arrancar, «0 bien listo»). Las de {@code ventana} y {@code nombre} responden cuando acaba el
 * comando, que puede ser más tarde: mientras, se siguen leyendo órdenes. Las órdenes:
 * <pre>
 *   ventana &lt;comando&gt; [k=v…]   por el camino de la ventana, con esos parámetros (enseña su diálogo, si lo hay)
 *   nombre  &lt;comando&gt; [k=v…]   por su nombre (sin diálogos)
 *   pestana &lt;texto&gt;            elige la pestaña cuyo título empieza por el texto
 *   boton   &lt;texto&gt;            espera un botón activo con ese texto a la vista y lo pulsa; si hay más de uno,
 *                              el de la ventana más nueva: la que tiene delante quien mira
 *   espera  &lt;texto&gt;            espera una ventana (no la del IDE) cuyo título empiece por el texto, o con una
 *                              etiqueta que lo contenga (el mensaje de un aviso)
 *   consola &lt;texto&gt;            espera a que la consola del IDE lo contenga
 *   cierra  &lt;texto&gt;            cierra (como su X) las ventanas cuyo título empieza por el texto
 *   linea   &lt;n&gt;                el cursor en la línea n del editor a la vista, como un clic en ella
 *   cierra_las_demas           cierra las pestañas del editor menos la elegida (como sus ×)
 *   activa  [texto]            pone delante, activa, la ventana del IDE (o la cuyo título empieza por el texto), y
 *                              el cursor de sus textos, sin parpadear: lo que se captura, igual cada vez
 *   geometria [texto]          dónde están, en el área cliente de la ventana del IDE, el editor, el panel de abajo y
 *                              el explorador (y la ventana cuyo título empieza por el texto); y su título
 *   fin                        sale
 * </pre>
 * Lo que espera, espera {@value #PLAZO} s como mucho; si no llega, responde MAL.
 */
public final class Escenas {

    private static final int PLAZO = 90;

    private static Path respuestas;
    private static FrmMain ventana;
    private static Comandos comandos;

    public static void main(String[] a) throws Exception {
        Path ordenes = Paths.get(a[0]);
        respuestas = Paths.get(a[1]);
        FrmMain.main(new String[0]);
        while (ventana == null) {
            for (Frame f : Frame.getFrames()) if (f instanceof FrmMain && f.isShowing()) ventana = (FrmMain) f;
            Thread.sleep(100);
        }
        comandos = (Comandos) campo("comandos");
        SwingUtilities.invokeAndWait(() -> ventana.setExtendedState(JFrame.MAXIMIZED_BOTH));
        responde("0", "bien listo");
        int hechas = 0;
        while (true) {
            List<String> ls = Files.exists(ordenes)
                    ? Files.readAllLines(ordenes, StandardCharsets.UTF_8) : Collections.<String>emptyList();
            while (hechas < ls.size()) {
                String l = ls.get(hechas++).trim();
                int sp = l.indexOf(' ');
                if (sp < 0) continue;
                String id = l.substring(0, sp), orden = l.substring(sp + 1).trim();
                try {
                    haz(id, orden);
                } catch (Exception e) {
                    responde(id, "MAL " + e);
                }
            }
            Thread.sleep(200);
        }
    }

    private static void haz(String id, String orden) throws Exception {
        String[] t = orden.split("\\s+");
        String resto = orden.indexOf(' ') < 0 ? "" : orden.substring(orden.indexOf(' ') + 1).trim();
        switch (t[0]) {
            case "ventana":
            case "nombre": {
                Map<String, Object> p = parametros(t);
                SwingUtilities.invokeLater(() -> {
                    CompletableFuture<Resultado> r = t[0].equals("ventana")
                            ? comandos.desdeLaVentana(t[1], p) : comandos.ejecuta(t[1], p);
                    if (r == null) {
                        responde(id, "MAL el comando no dio resultado");
                        return;
                    }
                    r.whenComplete((x, e) -> responde(id, e != null ? "MAL " + e
                            : x == null ? "MAL sin resultado" : (x.ok ? "bien " : "MAL ") + x.mensaje));
                });
                break;
            }
            case "pestana": {
                String ti = enLaVentana(() -> {
                    for (JTabbedPane tp : todos(ventana, JTabbedPane.class)) {
                        for (int i = 0; i < tp.getTabCount(); i++) {
                            String x = tp.getTitleAt(i);
                            if (x != null && x.startsWith(resto)) {
                                tp.setSelectedIndex(i);
                                return x;
                            }
                        }
                    }
                    return null;
                });
                responde(id, ti != null ? "bien " + ti : "MAL no hay ninguna pestaña «" + resto + "»");
                break;
            }
            case "boton": {
                AbstractButton b = hasta(() -> {
                    Window[] ws = Window.getWindows();
                    for (int i = ws.length - 1; i >= 0; i--) {   // la más nueva, primero
                        if (!ws[i].isShowing()) continue;
                        for (AbstractButton x : todos(ws[i], AbstractButton.class)) {
                            if (x.isShowing() && x.isEnabled() && resto.equals(x.getText())) return x;
                        }
                    }
                    return null;
                });
                if (b == null) {
                    responde(id, "MAL no apareció ningún botón «" + resto + "» en " + PLAZO + " s");
                    break;
                }
                String en = titulo(SwingUtilities.getWindowAncestor(b));
                SwingUtilities.invokeLater(b::doClick);   // después: si abre un diálogo modal, no se queda aquí
                responde(id, "bien en «" + en + "»");
                break;
            }
            case "espera": {
                String ti = hasta(() -> {
                    for (Window w : Window.getWindows()) {
                        if (!w.isShowing() || w == ventana) continue;
                        String x = titulo(w);
                        if (x != null && x.startsWith(resto)) return x;
                        for (JLabel lb : todos(w, JLabel.class)) {
                            if (lb.isShowing() && lb.getText() != null && lb.getText().contains(resto)) return x;
                        }
                    }
                    return null;
                });
                responde(id, ti != null ? "bien en «" + ti + "»"
                        : "MAL no apareció «" + resto + "» en " + PLAZO + " s");
                break;
            }
            case "consola": {
                JTextArea c = (JTextArea) campo("consolaArea");
                Boolean si = hasta(() -> c.getText().contains(resto) ? Boolean.TRUE : null);
                responde(id, si != null ? "bien" : "MAL la consola no dijo «" + resto + "» en " + PLAZO + " s");
                break;
            }
            case "cierra": {   // como la X de la ventana
                int n = enLaVentana(() -> {
                    int k = 0;
                    for (Window w : Window.getWindows()) {
                        String x = titulo(w);
                        if (w.isShowing() && w != ventana && x != null && x.startsWith(resto)) {
                            w.dispatchEvent(new WindowEvent(w, WindowEvent.WINDOW_CLOSING));
                            k++;
                        }
                    }
                    return k;
                });
                responde(id, n > 0 ? "bien " + n : "MAL no hay ninguna ventana «" + resto + "»");
                break;
            }
            case "linea": {
                int n = Integer.parseInt(t[1]);
                String r = enLaVentana(() -> {
                    for (JTextArea ta : todos(ventana, JTextArea.class)) {
                        if (!ta.isShowing() || !ta.getClass().getSimpleName().contains("SyntaxTextArea")) continue;
                        ta.setCaretPosition(ta.getLineStartOffset(n - 1));
                        ta.requestFocusInWindow();
                        return "bien";
                    }
                    return "MAL no hay ningún editor a la vista";
                });
                responde(id, r);
                break;
            }
            case "cierra_las_demas": {
                JTabbedPane ed = (JTabbedPane) campo("jTabbedPane1");
                Method m = FrmMain.class.getDeclaredMethod("closeTabAt", int.class);
                m.setAccessible(true);
                String r = enLaVentana(() -> {
                    int elegida = ed.getSelectedIndex();
                    for (int i = ed.getTabCount() - 1; i >= 0; i--) if (i != elegida) m.invoke(ventana, i);
                    return ed.getTabCount() == 1 ? "bien " + ed.getTitleAt(0) : "MAL quedan " + ed.getTabCount();
                });
                responde(id, r);
                break;
            }
            case "activa": {
                Window w = enLaVentana(() -> {
                    if (resto.isEmpty()) return ventana;
                    for (Window x : Window.getWindows()) {
                        String ti = titulo(x);
                        if (x.isShowing() && ti != null && ti.startsWith(resto)) return x;
                    }
                    return null;
                });
                if (w == null) {
                    responde(id, "MAL no hay ninguna ventana «" + resto + "»");
                    break;
                }
                SwingUtilities.invokeLater(() -> {
                    w.toFront();
                    w.requestFocus();
                    for (javax.swing.text.JTextComponent tc : todos(w, javax.swing.text.JTextComponent.class)) {
                        if (tc.getCaret() != null) tc.getCaret().setBlinkRate(0);
                    }
                });
                Boolean si = hasta(5, () -> w.isActive() ? Boolean.TRUE : null);
                responde(id, si != null ? "bien" : "MAL «" + titulo(w) + "» no se pudo poner delante: Windows no deja a"
                        + " un programa quitarle el foco a otro mientras se usa el ordenador");
                break;
            }
            case "geometria": {
                Component editor = (Component) campo("jTabbedPane1");
                Component abajo = (Component) campo("jTabbedPane2");
                Component explorador = (Component) campo("picoExplorer");
                String r = enLaVentana(() -> {
                    Component raiz = ventana.getRootPane();
                    Point o = raiz.getLocationOnScreen();
                    StringBuilder sb = new StringBuilder("bien");
                    sb.append(" cliente=").append(raiz.getWidth()).append(',').append(raiz.getHeight());
                    sb.append(";origen=").append(o.x).append(',').append(o.y);
                    sb.append(";editor=").append(rect(SwingUtilities.convertRectangle(
                            editor.getParent(), editor.getBounds(), raiz)));
                    sb.append(";abajo=").append(rect(SwingUtilities.convertRectangle(
                            abajo.getParent(), abajo.getBounds(), raiz)));
                    sb.append(";explorador=").append(rect(SwingUtilities.convertRectangle(
                            explorador.getParent(), explorador.getBounds(), raiz)));
                    sb.append(";principal=").append(ventana.getTitle());
                    if (!resto.isEmpty()) {
                        for (Window w : Window.getWindows()) {
                            String x = titulo(w);
                            if (!w.isShowing() || w == ventana || x == null || !x.startsWith(resto)) continue;
                            Rectangle b = w.getBounds();
                            b.translate(-o.x, -o.y);
                            sb.append(";ventana=").append(rect(b)).append(";titulo=").append(x);
                            break;
                        }
                    }
                    return sb.toString();
                });
                responde(id, r);
                break;
            }
            case "fin":
                responde(id, "bien fin");
                System.exit(0);
                break;
            default:
                responde(id, "MAL no sé hacer «" + orden + "»");
        }
    }

    /** Lo hace en el hilo de la ventana y devuelve lo que dé. */
    private static <T> T enLaVentana(Callable<T> c) throws Exception {
        Object[] r = new Object[2];
        SwingUtilities.invokeAndWait(() -> {
            try {
                r[0] = c.call();
            } catch (Exception e) {
                r[1] = e;
            }
        });
        if (r[1] != null) throw (Exception) r[1];
        @SuppressWarnings("unchecked") T x = (T) r[0];
        return x;
    }

    /** Lo mira cada 200 ms, en el hilo de la ventana, hasta que dé algo (o null, si pasa el plazo). */
    private static <T> T hasta(Callable<T> mira) throws Exception {
        return hasta(PLAZO, mira);
    }

    private static <T> T hasta(int segundos, Callable<T> mira) throws Exception {
        long fin = System.currentTimeMillis() + segundos * 1000L;
        while (true) {
            T x = enLaVentana(mira);
            if (x != null || System.currentTimeMillis() > fin) return x;
            Thread.sleep(200);
        }
    }

    private static Object campo(String nombre) throws Exception {
        Field f = FrmMain.class.getDeclaredField(nombre);
        f.setAccessible(true);
        return f.get(ventana);
    }

    private static String rect(Rectangle r) {
        return r.x + "," + r.y + "," + r.width + "," + r.height;
    }

    private static Map<String, Object> parametros(String[] t) {
        Map<String, Object> p = new LinkedHashMap<>();
        for (int i = 2; i < t.length; i++) {
            int eq = t[i].indexOf('=');
            String k = t[i].substring(0, eq), v = t[i].substring(eq + 1);
            if (v.equals("true") || v.equals("false")) p.put(k, Boolean.valueOf(v));
            else if (v.matches("-?\\d+")) p.put(k, Long.valueOf(v));
            else p.put(k, v);
        }
        return p;
    }

    private static String titulo(Window w) {
        if (w instanceof Frame) return ((Frame) w).getTitle();
        if (w instanceof java.awt.Dialog) return ((java.awt.Dialog) w).getTitle();
        return null;
    }

    private static <T> List<T> todos(Component c, Class<T> clase) {
        List<T> out = new ArrayList<>();
        if (clase.isInstance(c)) out.add(clase.cast(c));
        if (c instanceof Container) for (Component h : ((Container) c).getComponents()) out.addAll(todos(h, clase));
        return out;
    }

    /** Una línea por respuesta: los saltos de un mensaje de varias líneas, como « / ». */
    private static synchronized void responde(String id, String s) {
        try {
            Files.write(respuestas, Collections.singletonList(id + " " + s.replace("\r", "").replace("\n", " / ")),
                    StandardCharsets.UTF_8, StandardOpenOption.CREATE, StandardOpenOption.APPEND);
        } catch (IOException e) {
            System.err.println("escenas: " + e);
        }
    }
}
