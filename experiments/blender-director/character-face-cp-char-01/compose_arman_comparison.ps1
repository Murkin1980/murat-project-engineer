$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$root = 'C:\Projects\ai-serial-character-face-cp-char-01\results\arman-candidates'
$ref = 'C:\Projects\ai-serial-v2-pilot-scene-e01-s006\production\characters\arman_seitov\ARMAN_SEITOV_MASTER_CHARACTER_SHEET.jpg'
$out = Join-Path $root 'ARMAN_COMPARISON.png'
$w = 320; $h = 180; $cols = 4; $rows = 3
$bmp = New-Object System.Drawing.Bitmap ($w*$cols),($h*$rows)
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.Clear([System.Drawing.Color]::FromArgb(35,35,35))
$font = New-Object System.Drawing.Font 'Arial',10
$items = @(
  @('REFERENCE','', $ref),
  @('A','front','candidate_A_front.png'), @('B','front','candidate_B_front.png'), @('C','front','candidate_C_front.png'),
  @('REFERENCE','', $ref),
  @('A','three_quarter','candidate_A_three_quarter.png'), @('B','three_quarter','candidate_B_three_quarter.png'), @('C','three_quarter','candidate_C_three_quarter.png'),
  @('REFERENCE','', $ref),
  @('A','profile','candidate_A_profile.png'), @('B','profile','candidate_B_profile.png'), @('C','profile','candidate_C_profile.png')
)
for($i=0; $i -lt $items.Count; $i++) {
  $col = $i % $cols; $row = [math]::Floor($i / $cols)
  $path = $items[$i][2]; if(-not [IO.Path]::IsPathRooted($path)){ $path = Join-Path $root $path }
  $im = [System.Drawing.Image]::FromFile($path)
  $dst = New-Object System.Drawing.Rectangle ($col*$w),($row*$h),$w,$h
  $g.DrawImage($im,$dst)
  $g.DrawString(($items[$i][0]+' '+$items[$i][1]),$font,[System.Drawing.Brushes]::White,($col*$w+6),($row*$h+6))
  $im.Dispose()
}
$bmp.Save($out,[System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose()
Write-Output $out
