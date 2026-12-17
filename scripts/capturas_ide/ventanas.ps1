# ventanas.ps1 — las ventanas de las capturas del IDE para los docs (V9 #1005; lo llama capturas.py): las busca por un
# trozo de su título, las mueve y las captura, sin traerlas delante (PrintWindow: aunque otra las tape).
#
#   ventanas.ps1 -Listar
#   ventanas.ps1 -Mover <trozo> -X <x> -Y <y>
#   ventanas.ps1 -Delante <trozo>
#   ventanas.ps1 -Principal <trozo> -Salida <png> [-Encima "<trozo>|<trozo>..."] [-Recorte "x,y,ancho,alto"]
#   [-Espera <s>]   lo que espera a que aparezca cada ventana (20 s)
#
# Cada trozo tiene que estar en el título de UNA ventana a la vista (o ser el de una, entero): si no aparece, o hay
# dos, falla y lo dice.
# -Mover: la esquina de la ventana, en píxeles de la pantalla, sin cambiarle el tamaño (como arrastrarla).
# -Delante: la pone delante, activa (la que se captura sale como la ve quien la usa: su título, en negro), y comprueba
# que lo está. Windows no deja a un programa de fondo quitarle el primer plano a otro: se une un momento a la entrada
# del que lo tiene (AttachThreadInput), como las herramientas de automatización.
# La principal, por su área cliente (sin la barra de título de Windows); cada ventana de -Encima, con su marco visible
# (DWM), en su sitio respecto a la principal. -Recorte, en píxeles del área cliente de la principal.
param(
    [switch]$Listar,
    [string]$Mover = "",
    [string]$Delante = "",
    [int]$X = 0,
    [int]$Y = 0,
    [string]$Principal = "",
    [string]$Salida = "",
    [string]$Encima = "",
    [string]$Recorte = "",
    [int]$Espera = 20
)
$ErrorActionPreference = "Stop"
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { }   # lo que dice, a capturas.py

Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Text;
using System.Runtime.InteropServices;
public static class W {
    public delegate bool EnumProc(IntPtr h, IntPtr l);
    [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc f, IntPtr l);
    [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
    [DllImport("user32.dll", CharSet=CharSet.Unicode)]
    public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
    [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
    [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
    [StructLayout(LayoutKind.Sequential)] public struct POINT { public int X, Y; }
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
    [DllImport("user32.dll")] public static extern bool GetClientRect(IntPtr h, out RECT r);
    [DllImport("user32.dll")] public static extern bool ClientToScreen(IntPtr h, ref POINT p);
    [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint f);
    [DllImport("user32.dll")]
    public static extern bool SetWindowPos(IntPtr h, IntPtr after, int x, int y, int cx, int cy, uint flags);
    [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
    [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
    [DllImport("user32.dll")] public static extern bool BringWindowToTop(IntPtr h);
    [DllImport("user32.dll")] public static extern bool AttachThreadInput(uint de, uint a, bool unir);
    [DllImport("kernel32.dll")] public static extern uint GetCurrentThreadId();
    [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
    [DllImport("dwmapi.dll")] public static extern int DwmGetWindowAttribute(IntPtr h, int a, out RECT r, int n);
}
"@
[void][W]::SetProcessDPIAware()

function Ventanas {
    $lista = New-Object System.Collections.ArrayList
    $cb = [W+EnumProc]{
        param($h, $l)
        if ([W]::IsWindowVisible($h)) {
            $sb = New-Object System.Text.StringBuilder 512
            [void][W]::GetWindowText($h, $sb, 512)
            $t = $sb.ToString()
            if ($t.Length -gt 0) {
                $pid2 = 0; [void][W]::GetWindowThreadProcessId($h, [ref]$pid2)
                [void]$lista.Add([pscustomobject]@{ H = $h; Titulo = $t; Pid = $pid2 })
            }
        }
        return $true
    }
    [void][W]::EnumWindows($cb, [IntPtr]::Zero)
    return $lista
}

# La ventana a la vista con ese trozo en el título; espera a que aparezca.
function Busca([string]$trozo) {
    $hasta = (Get-Date).AddSeconds($Espera)
    while ($true) {
        $todas = @(Ventanas)
        $v = @($todas | Where-Object { $_.Titulo -ceq $trozo })
        if ($v.Count -eq 0) { $v = @($todas | Where-Object { $_.Titulo.Contains($trozo) }) }
        if ($v.Count -eq 1) { return $v[0].H }
        if ($v.Count -gt 1) {
            throw "hay $($v.Count) ventanas con «$trozo»: " + (($v | ForEach-Object { $_.Titulo }) -join " | ")
        }
        if ((Get-Date) -gt $hasta) { throw "no apareció ninguna ventana con «$trozo» en el título en $Espera s" }
        Start-Sleep -Milliseconds 250
    }
}

# La ventana entera (su rectángulo de GetWindowRect), pintada por ella misma.
function Pinta([IntPtr]$h) {
    $r = New-Object W+RECT
    [void][W]::GetWindowRect($h, [ref]$r)
    $bmp = New-Object System.Drawing.Bitmap ($r.R - $r.L), ($r.B - $r.T)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $hdc = $g.GetHdc()
    $ok = [W]::PrintWindow($h, $hdc, 2)   # PW_RENDERFULLCONTENT
    $g.ReleaseHdc($hdc); $g.Dispose()
    if (-not $ok) { throw "PrintWindow falló" }
    return @{ Bmp = $bmp; R = $r }
}

function Corta($bmp, [int]$x, [int]$y, [int]$w, [int]$hh) {
    $rect = New-Object System.Drawing.Rectangle $x, $y, $w, $hh
    return $bmp.Clone($rect, $bmp.PixelFormat)
}

if ($Listar) {
    Ventanas | ForEach-Object {
        $r = New-Object W+RECT; [void][W]::GetWindowRect($_.H, [ref]$r)
        "{0,-8} {1,5},{2,5} {3,5}x{4,-5} {5}" -f $_.Pid, $r.L, $r.T, ($r.R - $r.L), ($r.B - $r.T), $_.Titulo
    }
    exit 0
}

if ($Mover -ne "") {
    $h = Busca $Mover
    # SWP_NOSIZE 0x1 | SWP_NOZORDER 0x4 | SWP_NOACTIVATE 0x10
    if (-not [W]::SetWindowPos($h, [IntPtr]::Zero, $X, $Y, 0, 0, 0x15)) { throw "no se pudo mover «$Mover»" }
    "movida: $Mover -> $X,$Y"
    exit 0
}

if ($Delante -ne "") {
    $h = Busca $Delante
    $fg = [W]::GetForegroundWindow()
    if ($fg -ne $h) {
        $pidfg = 0
        $suyo = [W]::GetWindowThreadProcessId($fg, [ref]$pidfg)
        $mio = [W]::GetCurrentThreadId()
        $unidos = $false
        if ($suyo -ne 0 -and $suyo -ne $mio) { $unidos = [W]::AttachThreadInput($mio, $suyo, $true) }
        [void][W]::BringWindowToTop($h)
        [void][W]::SetForegroundWindow($h)
        if ($unidos) { [void][W]::AttachThreadInput($mio, $suyo, $false) }
    }
    $hasta = (Get-Date).AddSeconds(3)
    while ([W]::GetForegroundWindow() -ne $h) {
        if ((Get-Date) -gt $hasta) {
            $sb = New-Object System.Text.StringBuilder 512
            [void][W]::GetWindowText([W]::GetForegroundWindow(), $sb, 512)
            throw "«$Delante» no se pudo poner delante (lo está «$($sb.ToString())»)"
        }
        Start-Sleep -Milliseconds 100
    }
    "delante: $Delante"
    exit 0
}

if ($Principal -eq "" -or $Salida -eq "") { throw "falta -Principal o -Salida (o -Listar, -Mover o -Delante)" }

# La principal: su área cliente, en coordenadas de pantalla.
$hp = Busca $Principal
$p = Pinta $hp
$cr = New-Object W+RECT; [void][W]::GetClientRect($hp, [ref]$cr)
$o = New-Object W+POINT; [void][W]::ClientToScreen($hp, [ref]$o)
$lienzo = Corta $p.Bmp ($o.X - $p.R.L) ($o.Y - $p.R.T) $cr.R $cr.B
$p.Bmp.Dispose()

$g = [System.Drawing.Graphics]::FromImage($lienzo)
$encimas = @($Encima -split '\|' | Where-Object { $_ -ne "" })
foreach ($t in $encimas) {
    $he = Busca $t
    $e = Pinta $he
    $f = New-Object W+RECT
    [void][W]::DwmGetWindowAttribute($he, 9, [ref]$f, 16)   # DWMWA_EXTENDED_FRAME_BOUNDS: el marco que se ve
    $vis = Corta $e.Bmp ($f.L - $e.R.L) ($f.T - $e.R.T) ($f.R - $f.L) ($f.B - $f.T)
    $g.DrawImage($vis, ($f.L - $o.X), ($f.T - $o.Y), $vis.Width, $vis.Height)
    $vis.Dispose(); $e.Bmp.Dispose()
}
$g.Dispose()

$rc = @($Recorte -split ',' | Where-Object { $_ -ne "" } | ForEach-Object { [int]$_ })
if ($rc.Count -eq 4) {
    $c = Corta $lienzo $rc[0] $rc[1] $rc[2] $rc[3]
    $lienzo.Dispose(); $lienzo = $c
} elseif ($rc.Count -ne 0) {
    throw "-Recorte: «$Recorte» no son cuatro números"
}
$lienzo.Save($Salida, [System.Drawing.Imaging.ImageFormat]::Png)
"{0}: {1}x{2}" -f $Salida, $lienzo.Width, $lienzo.Height
$lienzo.Dispose()
