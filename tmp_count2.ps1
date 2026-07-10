$src='D:\Program Files\Desktop\report_v3_optimized.pptx'
$out='D:\Program Files\Desktop\电化学原理-李世峰.pptx'
Add-Type -AssemblyName System.IO.Compression.FileSystem
function CountNodes($path,$entryName){
  $zip=[System.IO.Compression.ZipFile]::OpenRead($path)
  $entry=$zip.GetEntry('ppt/slides/'+$entryName)
  $r=New-Object System.IO.StreamReader($entry.Open())
  $xmlText=$r.ReadToEnd();$r.Dispose();$zip.Dispose()
  $xml=[xml]$xmlText
  $ns=New-Object System.Xml.XmlNamespaceManager($xml.NameTable)
  $ns.AddNamespace('p','http://schemas.openxmlformats.org/presentationml/2006/main')
  return ($xml.SelectNodes('//p:cNvPr',$ns)|Measure-Object).Count
}
for($i=1;$i -le 11;$i++){
  $name='slide'+$i+'.xml'
  $a=CountNodes $src $name
  $b=CountNodes $out $name
  Write-Output ("$name source=$a out=$b delta=" + ($b-$a))
}
