$ErrorActionPreference = 'Stop'

$sourceCandidates = @(
    'D:\Program Files\Desktop\电化学原理汇报2-李世峰.pptx',
    'D:\Program Files\Desktop\电化学原理-李世峰.pptx',
    'D:\Program Files\Desktop\report_v3_optimized.pptx'
)
$sourcePpt = $null
foreach ($c in $sourceCandidates) {
    if (Test-Path -LiteralPath $c) { $sourcePpt = $c; break }
}
if (-not $sourcePpt) { throw '未找到可用源 PPT 文件。' }

$wordDoc = 'E:\微信聊天文件\xwechat_files\wxid_5ax5kdxxlid122_19d8\msg\file\2026-07\7.4(1).docx'
if (-not (Test-Path -LiteralPath $wordDoc)) { throw "未找到 Word 文稿: $wordDoc" }

$finalOutput = 'D:\Program Files\Desktop\电化学原理-李世峰.pptx'
Add-Type -AssemblyName System.IO.Compression.FileSystem

$workDir = Join-Path $env:TEMP ("ppt_edit_" + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $workDir | Out-Null
$rawDir = Join-Path $workDir 'raw'
New-Item -ItemType Directory -Path $rawDir | Out-Null

[System.IO.Compression.ZipFile]::ExtractToDirectory((Resolve-Path $sourcePpt), $rawDir)

$root = $null
$candidates = @($rawDir)
$candidates += Get-ChildItem -LiteralPath $rawDir -Directory | Select-Object -ExpandProperty FullName
foreach ($candidate in $candidates | Select-Object -Unique) {
    if (Test-Path -LiteralPath (Join-Path $candidate '[Content_Types].xml')) {
        $root = $candidate
        break
    }
}
if (-not $root) { throw '无法识别 PPT 解压后的根目录结构。' }

function Load-XmlUtf8 {
    param([Parameter(Mandatory=$true)][string]$Path)
    $doc = New-Object System.Xml.XmlDocument
    $doc.PreserveWhitespace = $true
    $doc.Load($Path)
    return $doc
}
function Escape-XmlText {
    param([string]$Text)
    if ($Text -eq $null) { return '' }
    $out = $Text
    $out = $out.Replace('&', '&amp;')
    $out = $out.Replace('<', '&lt;')
    $out = $out.Replace('>', '&gt;')
    return $out
}
function Split-ToBullets {
    param([Parameter(Mandatory=$true)][string[]]$Lines)
    $cleaned = @()
    foreach ($line in $Lines) {
        if ([string]::IsNullOrWhiteSpace($line)) { continue }
        if ($line -match '建议用时|各位老师|同学大家好|请各位老师|请各位同学|我的最后一句话|以上就是我的汇报|谢谢大家|请大家') { continue }
        $cleaned += $line.Trim()
    }
    if ($cleaned.Count -eq 0) { return @() }

    $text = [string]::Join(' ', $cleaned)
    $text = $text -replace '\s+', ' '
    $sentences = [regex]::Split($text, '[。！？!?；;]')

    $bullets = @()
    foreach ($s in $sentences) {
        $s = $s.Trim()
        if ($s.Length -lt 8) { continue }
        $parts = $s -split '，'
        foreach ($piece in $parts) {
            $piece = $piece.Trim()
            if ($piece.Length -lt 8) { continue }
            $bullets += ('• ' + $piece)
            if ($bullets.Count -ge 8) { break }
        }
        if ($bullets.Count -ge 8) { break }
    }

    $final = @()
    foreach ($item in $bullets) {
        if ($final -notcontains $item) {
            if ($item.Length -gt 72) {
                $final += ($item.Substring(0, 68) + '…')
            }
            else {
                $final += $item
            }
        }
        if ($final.Count -ge 4) { break }
    }
    return $final
}
function Add-ScriptTextShape {
    param(
        [System.Xml.XmlDocument]$SlideDoc,
        [System.Xml.XmlElement]$ShapeTree,
        [int]$Id,
        [string[]]$Bullets
    )
    if (-not $Bullets -or $Bullets.Count -eq 0) { return }

    $bodyLines = @()
    foreach ($b in $Bullets) {
        $safe = Escape-XmlText $b
        $bodyLines += "<a:p><a:r><a:rPr sz='900'><a:solidFill><a:srgbClr val='1F2937'/></a:solidFill><a:latin typeface='Microsoft YaHei'/></a:rPr><a:t>$safe</a:t></a:r></a:p>"
    }
    $bodyXml = [string]::Join("`r`n", $bodyLines)

    $shapeXml = @"
<p:sp xmlns:p='http://schemas.openxmlformats.org/presentationml/2006/main' xmlns:a='http://schemas.openxmlformats.org/drawingml/2006/main' xmlns:r='http://schemas.openxmlformats.org/officeDocument/2006/relationships'>
  <p:nvSpPr>
    <p:cNvPr id='$Id' name='Script Notes $Id'/>
    <p:cNvSpPr txBox='1'/>
    <p:nvPr/>
  </p:nvSpPr>
  <p:spPr>
    <a:xfrm>
      <a:off x='548640' y='5580000'/>
      <a:ext cx='11000000' cy='1080000'/>
    </a:xfrm>
    <a:prstGeom prst='roundRect'><a:avLst/></a:prstGeom>
    <a:solidFill><a:srgbClr val='F6F7F8'/></a:solidFill>
    <a:ln w='12700'><a:solidFill><a:srgbClr val='DCE0E6'/></a:solidFill></a:ln>
  </p:spPr>
  <p:txBody>
    <a:bodyPr vert='horz' anchor='t' lIns='152400' tIns='114300' rIns='152400' bIns='114300'/>
    <a:lstStyle/>
    $bodyXml
  </p:txBody>
</p:sp>
"@

    $fragment = New-Object System.Xml.XmlDocument
    $fragment.LoadXml($shapeXml)
    $shapeNode = $SlideDoc.ImportNode($fragment.DocumentElement, $true)
    [void]$ShapeTree.AppendChild($shapeNode)
}

# 解析文稿到每页句组
$wordZip = [System.IO.Compression.ZipFile]::OpenRead($wordDoc)
$docEntry = $wordZip.GetEntry('word/document.xml')
if (-not $docEntry) { throw 'word/document.xml not found in docx.' }
$wordReader = New-Object System.IO.StreamReader($docEntry.Open())
$wordXml = $wordReader.ReadToEnd()
$wordReader.Close(); $wordZip.Dispose()
$wordDom = [xml]$wordXml
$wNs = New-Object System.Xml.XmlNamespaceManager($wordDom.NameTable)
$wNs.AddNamespace('w', 'http://schemas.openxmlformats.org/wordprocessingml/2006/main')

$sections = @{}
$curr = $null
foreach ($p in $wordDom.SelectNodes('//w:p', $wNs)) {
    $ts = $p.SelectNodes('.//w:t', $wNs)
    if (-not $ts) { continue }
    $line = ''
    foreach ($t in $ts) { $line += $t.InnerText }
    $line = $line.Trim()
    if (-not $line) { continue }

    if ($line -match '^第(\d+)页') {
        $curr = [int]$Matches[1]
        if (-not $sections.ContainsKey($curr)) { $sections[$curr] = @() }
        continue
    }
    if ($null -ne $curr) {
        $sections[$curr] += ,$line
    }
}

$slideBullets = @{}
for ($i = 1; $i -le 11; $i++) {
    if ($sections.ContainsKey($i)) { $slideBullets[$i] = Split-ToBullets -Lines $sections[$i] }
    else { $slideBullets[$i] = @() }
}

# 主题色
$themeDoc = Load-XmlUtf8 (Join-Path $root 'ppt/theme/theme1.xml')
$themeNs = New-Object System.Xml.XmlNamespaceManager($themeDoc.NameTable)
$themeNs.AddNamespace('a', 'http://schemas.openxmlformats.org/drawingml/2006/main')
$themeColorMap = @{
    accent1 = '334155'
    accent2 = '334155'
    accent3 = '475569'
    accent4 = '64748B'
    accent5 = '1F2937'
    accent6 = '94A3B8'
    dk2 = '1E293B'
    lt2 = 'F6F7F8'
    hlink = '334155'
    folHlink = '334155'
}
foreach ($k in $themeColorMap.Keys) {
    $n = $themeDoc.SelectSingleNode("//a:${k}", $themeNs)
    if (-not $n) { continue }
    $c = $n.SelectSingleNode('./a:srgbClr', $themeNs)
    if ($c) {
        $c.SetAttribute('val', $themeColorMap[$k])
    }
}
$fontNodes = @(
    $themeDoc.SelectSingleNode("//*[local-name()='majorFont']/*[local-name()='latin']"),
    $themeDoc.SelectSingleNode("//*[local-name()='minorFont']/*[local-name()='latin']"),
    $themeDoc.SelectSingleNode("//*[local-name()='majorFont']/*[local-name()='ea']"),
    $themeDoc.SelectSingleNode("//*[local-name()='majorFont']/*[local-name()='cs']"),
    $themeDoc.SelectSingleNode("//*[local-name()='minorFont']/*[local-name()='ea']"),
    $themeDoc.SelectSingleNode("//*[local-name()='minorFont']/*[local-name()='cs']")
)
foreach ($fn in $fontNodes) { if ($fn) { $fn.SetAttribute('typeface', 'Microsoft YaHei') } }
$themeDoc.Save((Join-Path $root 'ppt/theme/theme1.xml'))

$colorMap = @{
    '0F766E' = '1F2937'
    '1F2937' = '1E293B'
    '2563EB' = '334155'
    '475569' = '334155'
    '64748B' = '475569'
    '94A3B8' = '64748B'
    'BE185D' = '334155'
    'D5E2DF' = 'DCE0E6'
    'D97706' = 'A16207'
    'F7FAF9' = 'F6F7F8'
    'F6F7F8' = 'F6F7F8'
}

# 每页加描述性文本块并简化色彩
$slideFiles = Get-ChildItem -LiteralPath (Join-Path $root 'ppt/slides') -Filter 'slide*.xml' | Sort-Object Name
foreach ($slide in $slideFiles) {
    if ($slide.Name -notmatch '^slide(\d+)\.xml$') { continue }
    $idx = [int]$Matches[1]
    $sdoc = Load-XmlUtf8 -Path $slide.FullName
    $ns = New-Object System.Xml.XmlNamespaceManager($sdoc.NameTable)
    $ns.AddNamespace('a', 'http://schemas.openxmlformats.org/drawingml/2006/main')
    $ns.AddNamespace('p', 'http://schemas.openxmlformats.org/presentationml/2006/main')

    foreach ($c in $sdoc.SelectNodes('//a:srgbClr', $ns)) {
        $v = $c.GetAttribute('val')
        if ($colorMap.ContainsKey($v)) { $c.SetAttribute('val', $colorMap[$v]) }
    }

    $spTree = $sdoc.SelectSingleNode('/p:sld/p:cSld/p:spTree', $ns)
    if ($spTree -and $slideBullets[$idx].Count -gt 0) {
        $existing = $sdoc.SelectNodes("//p:cNvPr[contains(@name, 'Script Notes')]", $ns)
        if ($existing.Count -eq 0) {
            $maxId = 0
            foreach ($cn in $sdoc.SelectNodes('//p:cNvPr', $ns)) {
                $v = 0
                if ([int]::TryParse($cn.GetAttribute('id'), [ref]$v) -and $v -gt $maxId) {
                    $maxId = $v
                }
            }
            Add-ScriptTextShape -SlideDoc $sdoc -ShapeTree $spTree -Id ($maxId + 1) -Bullets $slideBullets[$idx]
        }
    }

    $sdoc.Save($slide.FullName)
}

# 同步母版颜色（可选，减少散色）
foreach ($master in Get-ChildItem -LiteralPath (Join-Path $root 'ppt/slideMasters') -Filter '*.xml') {
    $md = Load-XmlUtf8 -Path $master.FullName
    $mn = New-Object System.Xml.XmlNamespaceManager($md.NameTable)
    $mn.AddNamespace('a', 'http://schemas.openxmlformats.org/drawingml/2006/main')
    foreach ($c in $md.SelectNodes('//a:srgbClr', $mn)) {
        $v = $c.GetAttribute('val')
        if ($colorMap.ContainsKey($v)) { $c.SetAttribute('val', $colorMap[$v]) }
    }
    $md.Save($master.FullName)
}

if (Test-Path -LiteralPath $finalOutput) { Remove-Item -LiteralPath $finalOutput -Force }
[System.IO.Compression.ZipFile]::CreateFromDirectory($root, $finalOutput, [System.IO.Compression.CompressionLevel]::Optimal, $false)

$check = [System.IO.Compression.ZipFile]::OpenRead($finalOutput)
$hasCT = $null -ne $check.GetEntry('[Content_Types].xml')
$hasSlide = $null -ne $check.GetEntry('ppt\slides\slide1.xml')
$notes = 0
foreach ($entry in $check.Entries) {
    if ($entry.FullName -match '^ppt\\slides\\slide\d+\.xml$') {
        $sr = New-Object System.IO.StreamReader($entry.Open())
        $txt = $sr.ReadToEnd()
        $sr.Dispose()
        if ($txt -match 'Script Notes') { $notes++ }
    }
}
$check.Dispose()
if (-not $hasCT -or -not $hasSlide) { throw '输出文件结构不完整。' }
Write-Output "输出已生成: $finalOutput"
Write-Output "已添加提示文本框的页数: $notes"

Remove-Item -Recurse -Force $workDir
