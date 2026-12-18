param([string]$Proc = "POS", [string]$Out, [int]$Id = 0)
# Composites every visible top-level window of a process (bottom-to-top z-order) using
# PrintWindow, so screen overlays (e.g. automation borders) never appear in the capture.
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @"
using System; using System.Collections.Generic; using System.Drawing; using System.Runtime.InteropServices;
public class Cap {
  [DllImport("user32.dll")] static extern bool EnumWindows(EnumProc f, IntPtr l);
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint f);
  [DllImport("dwmapi.dll")] static extern int DwmGetWindowAttribute(IntPtr h, int a, out RECT r, int s);
  [DllImport("user32.dll")] static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] static extern bool SetProcessDPIAware();
  public struct RECT { public int L, T, R, B; }
  public static string Run(int pid, string path) {
    SetProcessDPIAware();
    var wins = new List<IntPtr>();
    EnumWindows((h, l) => { uint p; GetWindowThreadProcessId(h, out p);
      if (p == pid && IsWindowVisible(h)) wins.Add(h); return true; }, IntPtr.Zero);
    wins.Reverse(); // EnumWindows is top-first
    int W = 2560, H = 1440;
    using (var canvas = new Bitmap(W, H)) using (var g = Graphics.FromImage(canvas)) {
      g.Clear(Color.FromArgb(240,240,240));
      int n = 0;
      foreach (var h in wins) {
        RECT r; GetWindowRect(h, out r);
        int w = r.R - r.L, hh = r.B - r.T; if (w < 20 || hh < 20) continue;
        using (var bmp = new Bitmap(w, hh)) {
          using (var bg = Graphics.FromImage(bmp)) { var dc = bg.GetHdc(); PrintWindow(h, dc, 2); bg.ReleaseHdc(dc); }
          g.DrawImage(bmp, r.L, r.T); n++;
        }
      }
      canvas.Save(path, System.Drawing.Imaging.ImageFormat.Png);
      return n + " windows";
    }
  }
}
"@
if ($Id) { $p = Get-Process -Id $Id } else { $p = Get-Process $Proc | Sort-Object StartTime | Select-Object -First 1 }
[Cap]::Run($p.Id, $Out)

