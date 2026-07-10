$src='D:\Program Files\Desktop\report_v3_optimized.pptx'
$out='D:\Program Files\Desktop\电化学原理-李世峰.pptx'
Add-Type -AssemblyName System.IO.Compression.FileSystem
function Get-Counts($path){
  $zip=[System.IO.Compression.ZipFile]::OpenRead($path)
  $items=@{}
  foreach($e in $zip.Entries){
    if($e.FullName -like 'ppt/slides/slide*.xml'){
      $reader = New-Object System.IO.StreamReader($e.Open())
      $xmlText = $reader.ReadToEnd();
      $reader.Close()
      $xml=[xml]$xmlText
      $ns=New-Object System.Xml.XmlNamespaceManager($xml.NameTable)
      $ns.AddNamespace('p','http://schemas.openxmlformats.org/presentationml/2006/main')
      $count=($xml.SelectNodes('//p:cNvPr',$ns) | Measure-Object).Count
      $items[$e.Name]=$count
    }
  }
  $zip.Dispose()
  return $items
}
$a=Get-Counts $src
$b=Get-Counts $out
foreach($k in $a.Keys){
  $d=$b[$k]-$a[$k]
  if($d -ne 0){ Write-Output ($k + ' delta=' + $d) }
}
