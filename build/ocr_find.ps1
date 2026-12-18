param([string[]]$Images, [string]$Pattern = "BUPHARC|BUPHAR|PHARCO", [string]$Out)
# Uses the built-in Windows 10 OCR engine to find words matching $Pattern.
# Images are upscaled 2x before OCR for small UI text; boxes are reported in original pixels.
Add-Type -AssemblyName System.Runtime.WindowsRuntime
Add-Type -AssemblyName System.Drawing
$null = [Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType = WindowsRuntime]
$null = [Windows.Graphics.Imaging.BitmapDecoder, Windows.Foundation, ContentType = WindowsRuntime]
$null = [Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime]
$asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Await($op, [Type]$t) { $task = $asTask.MakeGenericMethod($t).Invoke($null, @($op)); $task.Wait(-1) | Out-Null; $task.Result }
$engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
$result = @{}
$tmp = Join-Path $env:TEMP "ocr_up.png"
foreach ($img in $Images) {
    $scale = 2
    $bmp = [System.Drawing.Image]::FromFile($img)
    if ($bmp.Width * $scale -gt 4000) { $scale = [Math]::Max(1, [Math]::Floor(4000 / $bmp.Width)) }
    $big = New-Object System.Drawing.Bitmap ($bmp.Width * $scale), ($bmp.Height * $scale)
    $g = [System.Drawing.Graphics]::FromImage($big); $g.InterpolationMode = 'HighQualityBicubic'
    $g.DrawImage($bmp, 0, 0, $big.Width, $big.Height); $g.Dispose(); $bmp.Dispose()
    $big.Save($tmp, [System.Drawing.Imaging.ImageFormat]::Png); $big.Dispose()
    $file = Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync($tmp)) ([Windows.Storage.StorageFile])
    $stream = Await ($file.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
    $dec = Await ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream)) ([Windows.Graphics.Imaging.BitmapDecoder])
    $sb = Await ($dec.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
    $ocr = Await ($engine.RecognizeAsync($sb)) ([Windows.Media.Ocr.OcrResult])
    $boxes = @()
    foreach ($line in $ocr.Lines) { foreach ($w in $line.Words) {
        if ($w.Text -match $Pattern) {
            $r = $w.BoundingRect
            $x0 = [int][Math]::Floor($r.X / $scale) - 3
            $y0 = [int][Math]::Floor($r.Y / $scale) - 3
            $x1 = [int][Math]::Ceiling(($r.X + $r.Width) / $scale) + 3
            $y1 = [int][Math]::Ceiling(($r.Y + $r.Height) / $scale) + 3
            $boxes += ,@($x0, $y0, $x1, $y1)
        } } }
    $stream.Dispose()
    $result[(Split-Path $img -Leaf)] = $boxes
    Write-Host ("{0}: {1}" -f (Split-Path $img -Leaf), $boxes.Count)
}
$result | ConvertTo-Json -Depth 5 | Out-File $Out -Encoding utf8
