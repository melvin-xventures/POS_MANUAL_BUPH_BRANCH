param([int]$Id, [string]$Name, [int]$Pad = 0)
# Capture all windows of a process (PrintWindow, no screen overlays) and crop to the
# union of its visible windows plus padding. Saves raw3\<Name>.png
Add-Type -AssemblyName System.Drawing
Add-Type -TypeDefinition @"
using System; using System.Collections.Generic; using System.Runtime.InteropServices;
public class WU {
  public delegate bool EP(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EP f, IntPtr l);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint p);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out R r);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern int GetWindowTextLength(IntPtr h);
  public struct R { public int L, T, Rt, B; }
  public static List<int[]> Rects(uint pid) {
    var o = new List<int[]>();
    EnumWindows((h, l) => { uint p; GetWindowThreadProcessId(h, out p);
      if (p == pid && IsWindowVisible(h) && GetWindowTextLength(h) > 0) { R r; GetWindowRect(h, out r); if (r.Rt - r.L > 40 && r.B - r.T > 30) o.Add(new[]{r.L, r.T, r.Rt, r.B}); }
      return true; }, IntPtr.Zero);
    return o; }
}
"@
[WU]::SetProcessDPIAware() | Out-Null
$raw = Join-Path $PSScriptRoot "..\raw3\$Name`_full.png"
& (Join-Path $PSScriptRoot capture.ps1) -Id $Id -Out $raw | Out-Null
$rs = [WU]::Rects([uint32]$Id)
$x0 = ($rs | % { $_[0] } | Measure -Minimum).Minimum - $Pad; $y0 = ($rs | % { $_[1] } | Measure -Minimum).Minimum - $Pad
$x1 = ($rs | % { $_[2] } | Measure -Maximum).Maximum + $Pad; $y1 = ($rs | % { $_[3] } | Measure -Maximum).Maximum + $Pad
$x0 = [Math]::Max(0, $x0); $y0 = [Math]::Max(0, $y0)
$img = [System.Drawing.Image]::FromFile((Resolve-Path $raw))
$x1 = [Math]::Min($img.Width, $x1); $y1 = [Math]::Min($img.Height, $y1)
$bmp = New-Object System.Drawing.Bitmap ($x1 - $x0), ($y1 - $y0)
$g = [System.Drawing.Graphics]::FromImage($bmp); $g.Clear([System.Drawing.Color]::FromArgb(241,245,249))
$g.DrawImage($img, (New-Object System.Drawing.Rectangle 0, 0, $bmp.Width, $bmp.Height), $x0, $y0, $bmp.Width, $bmp.Height, 'Pixel')
$g.Dispose(); $img.Dispose()
$out = Join-Path $PSScriptRoot "..\raw3\$Name.png"
$bmp.Save($out, [System.Drawing.Imaging.ImageFormat]::Png); $bmp.Dispose()
"$Name : $($rs.Count) windows, crop $x0,$y0,$x1,$y1"
