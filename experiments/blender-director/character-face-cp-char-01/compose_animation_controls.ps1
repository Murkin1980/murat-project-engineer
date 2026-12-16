$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$root='C:\Projects\ai-serial-character-face-cp-char-01\results\animation-demo\control-frames'; $out=Join-Path $root 'FACIAL_ANIMATION_CONTROL_SHEET.png'
$files=Get-ChildItem -LiteralPath $root -Filter 'frame_*.png' | Sort-Object Name
$w=416; $h=240; $cols=4; $rows=[math]::Ceiling($files.Count/$cols)
$bmp=New-Object System.Drawing.Bitmap ($w*$cols),($h*$rows); $g=[System.Drawing.Graphics]::FromImage($bmp); $g.Clear([System.Drawing.Color]::FromArgb(35,35,35)); $font=New-Object System.Drawing.Font 'Arial',10
for($i=0;$i -lt $files.Count;$i++){ $im=[System.Drawing.Image]::FromFile($files[$i].FullName); $x=($i%$cols)*$w; $y=[math]::Floor($i/$cols)*$h; $g.DrawImage($im,(New-Object System.Drawing.Rectangle $x,$y,$w,$h)); $g.DrawString($files[$i].BaseName,$font,[System.Drawing.Brushes]::White,$x+6,$y+6); $im.Dispose() }
$bmp.Save($out,[System.Drawing.Imaging.ImageFormat]::Png); $g.Dispose(); $bmp.Dispose(); Write-Output $out
