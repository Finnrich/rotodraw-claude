param($out)
Add-Type -AssemblyName System.Drawing
$f=New-Object Drawing.FontFamily 'Arial Rounded MT Bold'
$e=1000.0;$p=New-Object Drawing.Drawing2D.GraphicsPath
$asc=$f.GetCellAscent('Regular')/$f.GetEmHeight('Regular')*$e
$p.AddString('17',$f,0,$e,(New-Object Drawing.PointF 0,(-$asc)),[Drawing.StringFormat]::GenericTypographic)
$p.Flatten((New-Object Drawing.Drawing2D.Matrix),0.5)
$c=[Globalization.CultureInfo]::InvariantCulture
$l=for($i=0;$i -lt $p.PointCount;$i++){ '{0} {1} {2}' -f $p.PathTypes[$i],$p.PathPoints[$i].X.ToString($c),$p.PathPoints[$i].Y.ToString($c)}
[IO.File]::WriteAllLines($out,$l); $f.Name
