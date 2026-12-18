param([int]$Id, [string]$Name, [int]$W = 1920, [int]$H = 1080)
# Capture a window (overlay-free) and crop it to the window size at the top-left.
$root = "D:\SERVER FILES\POS manual"
& "$root\build\capture.ps1" -Id $Id -Out "$root\raw3\$Name.png" | Out-Null
python -c "from PIL import Image; p=r'$root\raw3\$Name.png'; Image.open(p).crop((0,0,$W,$H)).save(p)"
"saved raw3\$Name.png"
