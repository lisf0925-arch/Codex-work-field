$ErrorActionPreference = 'Stop'

$sourcePpt = 'D:\Program Files\Desktop\report_v3_optimized.pptx'
$wordDoc  = 'E:\微信聊天文件\xwechat_files\wxid_5ax5kdxxlid122_19d8\msg\file\2026-07\7.4(1).docx'
$outputPpt = 'D:\Program Files\Desktop\电化学原理-李世峰.pptx'

Add-Type -AssemblyName System.IO.Compression.FileSystem

if (-not (Test-Path -LiteralPath $sourcePpt)) { throw "未找到源 PPT: $sourcePpt" }
if (-not (Test-Path -LiteralPath $wordDoc))  { throw "未找到 Word 文稿: $wordDoc" }

$workDir = Join-Path $env:TEMP ("ppt_edit_" + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $workDir | Out-Null
$extracted = Join-Path $workDir 'expanded'
New-Item -ItemType Directory -Path $extracted | Out-Null

[System.IO.Compression.ZipFile]::ExtractToDirectory((Resolve-Path $sourcePpt), $extracted)

function Load-XmlUtf8 {
    param([Parameter(Mandatory=$true)][string]$Path)
    $doc = New-Object System.Xml.XmlDocument
    $doc.PreserveWhitespace = $true
    $doc.Load($Path)
    return $doc
}

function Get-DocxSections {
    param([Parameter(Mandatory=$true)][string]$DocxPath)

    $zip = [System.IO.Compression.ZipFile]::OpenRead($DocxPath)
    $entry = $zip.GetEntry('word/document.xml')
    if (-not $entry) { throw 'word/document.xml not found in docx.' }
    $reader = New-Object System.IO.StreamReader($entry.Open())
    $xmlText = $reader.ReadToEnd()
    $reader.Close()
    $zip.Dispose()

    $doc = [xml]$xmlText
    $wNs = New-Object System.Xml.XmlNamespaceManager($doc.NameTable)
    $wNs.AddNamespace('w', 'http://schemas.openxmlformats.org/wordprocessingml/2006/main')

    $paragraphs = $doc.SelectNodes('//w:p', $wNs)
    $lines = @()
    foreach ($p in $paragraphs) {
        $ts = $p.SelectNodes('.//w:t', $wNs)
        if (-not $ts) { continue }
        $line = ''
        foreach ($t in $ts) { $line += $t.InnerText }
        $line = $line.Trim()
        if ($line) { $lines += $line }
    }

    $sections = @{}
    $current = $null
    foreach ($line in $lines) {
        if ($line -match '^第(\d+)页') {
            $current = [int]$Matches[1]
            if (-not $sections.ContainsKey($current)) { $sections[$current] = @() }
            continue
        }
        if ($null -ne $current) {
            $sections[$current] += ,$line
        }
    }
    return $sections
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
        if ($final.Count -ge 6) { break }
    }
    return $final | Select-Object -First 4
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

function Add-ScriptTextShape {
    param(
        [System.Xml.XmlDocument]$SlideDoc,
        [System.Xml.XmlElement]$ShapeTree,
        [int]$Id,
        [string[]]$Bullets
    )
    if (-not $Bullets -or $Bullets.Count -eq 0) { return }

    $nsP = 'http://schemas.openxmlformats.org/presentationml/2006/main'
    $nsA = 'http://schemas.openxmlformats.org/drawingml/2006/main'
    $nsR = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'

    $bodyLines = @()
    foreach ($bullet in $Bullets) {
        $safe = Escape-XmlText $bullet
        $bodyLines += "<a:p><a:r><a:rPr sz='900' lang='zh-CN'><a:solidFill><a:srgbClr val='1F2937'/></a:solidFill><a:latin typeface='Microsoft YaHei'/></a:rPr><a:t>$safe</a:t></a:r></a:p>"
    }
    $bodyXml = [string]::Join("`r`n", $bodyLines)

    # 统一下方文本区域（左对齐宽条）
    $x = 548640      # 0.6 in
    $y = 5580000     # 6.1 in
    $w = 11000000    # 12.0 in
    $h = 1080000     # 1.18 in

    $shapeXml = @"
<p:sp xmlns:p='$nsP' xmlns:a='$nsA' xmlns:r='$nsR'>
  <p:nvSpPr>
    <p:cNvPr id='$Id' name='Script Notes $Id'/>
    <p:cNvSpPr txBox='1'/>
    <p:nvPr/>
  </p:nvSpPr>
  <p:spPr>
    <a:xfrm>
      <a:off x='$x' y='$y'/>
      <a:ext cx='$w' cy='$h'/>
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

$sections = Get-DocxSections -DocxPath $wordDoc
$slideBullets = @{}
for ($i=1; $i -le 11; $i++) {
    if ($sections.ContainsKey($i)) {
        $slideBullets[$i] = Split-ToBullets -Lines $sections[$i]
    }
    else {
        $slideBullets[$i] = @()
    }
}

$themePath = Join-Path $extracted 'ppt/theme/theme1.xml'
$themeDoc = Load-XmlUtf8 -Path $themePath
$nsTheme = New-Object System.Xml.XmlNamespaceManager($themeDoc.NameTable)
$nsTheme.AddNamespace('a', 'http://schemas.openxmlformats.org/drawingml/2006/main')
$themeColorMap = @{
    'accent1' = '334155'
    'accent2' = '334155'
    'accent3' = '475569'
    'accent4' = '64748B'
    'accent5' = '1F2937'
    'accent6' = '94A3B8'
    'dk2'     = '1E293B'
    'lt2'     = 'F6F7F8'
    'hlink'   = '334155'
    'folHlink'= '334155'
}
foreach ($key in $themeColorMap.Keys) {
    $node = $themeDoc.SelectSingleNode("//a:${key}", $nsTheme)
    if (-not $node) { continue }
    $colorNode = $node.SelectSingleNode('./a:srgbClr', $nsTheme)
    if ($colorNode) {
        $colorNode.SetAttribute('val', $themeColorMap[$key])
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
foreach ($node in $fontNodes) {
    if ($node) { $node.SetAttribute('typeface', 'Microsoft YaHei') }
}
$themeDoc.Save($themePath)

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

$slideFiles = Get-ChildItem -Path (Join-Path $extracted 'ppt/slides') -Filter 'slide*.xml' | Sort-Object Name
foreach ($slideFile in $slideFiles) {
    if ($slideFile.Name -notmatch '^slide(\d+)\.xml$') { continue }
    $slideIndex = [int]$Matches[1]

    $slideDoc = Load-XmlUtf8 -Path $slideFile.FullName
    $ns = New-Object System.Xml.XmlNamespaceManager($slideDoc.NameTable)
    $ns.AddNamespace('a', 'http://schemas.openxmlformats.org/drawingml/2006/main')
    $ns.AddNamespace('p', 'http://schemas.openxmlformats.org/presentationml/2006/main')

    foreach ($c in $slideDoc.SelectNodes('//a:srgbClr', $ns)) {
        $current = $c.GetAttribute('val')
        if ($colorMap.ContainsKey($current)) {
            $c.SetAttribute('val', $colorMap[$current])
        }
    }

    $spTree = $slideDoc.SelectSingleNode('/p:sld/p:cSld/p:spTree', $ns)
    if (-not $spTree) { $slideDoc.Save($slideFile.FullName); continue }

    $maxId = 0
    foreach ($cn in $slideDoc.SelectNodes('//p:cNvPr', $ns)) {
        $idVal = 0
        if ([int]::TryParse($cn.GetAttribute('id'), [ref]$idVal)) {
            if ($idVal -gt $maxId) { $maxId = $idVal }
        }
    }

    if ($slideBullets.ContainsKey($slideIndex) -and $slideBullets[$slideIndex].Count -gt 0) {
        Add-ScriptTextShape -SlideDoc $slideDoc -ShapeTree $spTree -Id ($maxId + 1) -Bullets $slideBullets[$slideIndex]
    }

    $slideDoc.Save($slideFile.FullName)
}

$slideMasters = Get-ChildItem -Path (Join-Path $extracted 'ppt/slideMasters') -Filter '*.xml'
foreach ($m in $slideMasters) {
    $xml = Load-XmlUtf8 -Path $m.FullName
    $ns = New-Object System.Xml.XmlNamespaceManager($xml.NameTable)
    $ns.AddNamespace('a', 'http://schemas.openxmlformats.org/drawingml/2006/main')
    foreach ($c in $xml.SelectNodes('//a:srgbClr', $ns)) {
        $current = $c.GetAttribute('val')
        if ($colorMap.ContainsKey($current)) {
            $c.SetAttribute('val', $colorMap[$current])
        }
    }
    $xml.Save($m.FullName)
}

[System.IO.Compression.ZipFile]::CreateFromDirectory($extracted, $outputPpt, [System.IO.Compression.CompressionLevel]::Optimal, $false)

# 简单校验：生成的 zip 顶层必须含 [Content_Types].xml
$checkZip = [System.IO.Compression.ZipFile]::OpenRead($outputPpt)
$hasContentTypes = $null -ne $checkZip.GetEntry('[Content_Types].xml')
$firstSlide = $checkZip.GetEntry('ppt\slides\slide1.xml')
$checkZip.Dispose()
if (-not $hasContentTypes -or -not $firstSlide) {
    throw '输出文件结构不完整，请检查。'
}

Write-Output "输出已生成: $outputPpt"

Remove-Item -Recurse -Force $workDir
