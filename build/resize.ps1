param([int]$Id, [int]$W = 1920, [int]$H = 1080, [int]$X = 0, [int]$Y = 0)
# Restore a window from maximized and size it to a common screen resolution.
Add-Type @"
using System; using System.Runtime.InteropServices;
public class Win { [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int c);
[DllImport("user32.dll")] public static extern bool MoveWindow(IntPtr h, int x, int y, int w, int hh, bool r);
[DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
[DllImport("user32.dll")] public static extern bool SetProcessDPIAware(); }
"@
[Win]::SetProcessDPIAware() | Out-Null
$hw = (Get-Process -Id $Id).MainWindowHandle
[Win]::ShowWindow($hw, 9) | Out-Null   # SW_RESTORE
Start-Sleep -Milliseconds 300
[Win]::MoveWindow($hw, $X, $Y, $W, $H, $true) | Out-Null
[Win]::SetForegroundWindow($hw) | Out-Null
"resized $Id to ${W}x${H}"
