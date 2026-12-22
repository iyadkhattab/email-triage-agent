# Saves every page listed in pages.txt. Takes no arguments. Claude may run this file but not edit it.
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$dir  = Join-Path $root ('snapshots\' + (Get-Date -Format 'yyyy-MM-dd_HHmmss'))
New-Item -ItemType Directory -Path $dir | Out-Null
$log = @()
foreach ($line in Get-Content (Join-Path $root 'pages.txt')) {
    $line = $line.Trim()
    if (-not $line -or $line.StartsWith('#')) { continue }
    $name, $url = $line -split '\s+', 2
    $html = Join-Path $dir "$name.html"
    $info = & curl.exe -sS -L --max-time 30 -o $html -w '%{http_code} %{url_effective}' $url
    $code, $final = "$info" -split ' ', 2
    $ok = ($code -eq '200') -and (Test-Path $html) -and ((Get-Item $html).Length -gt 0)
    if ($ok -and (([uri]$final).Host -ne ([uri]$url).Host)) { $ok = $false }
    if ($ok) {
        $t = Get-Content $html -Raw -Encoding UTF8
        $t = $t -replace '(?is)<(script|style|head)\b.*?</\1>', ''
        $t = $t -replace '(?i)</?(p|div|h[1-6]|li|ul|tr|br)\b[^>]*>', "`n" -replace '<[^>]+>', ''
        $t = [System.Net.WebUtility]::HtmlDecode($t)
        $t = ($t -split "`n" | ForEach-Object { $_.Trim() } | Where-Object { $_ }) -join "`n"
        Set-Content (Join-Path $dir "$name.txt") $t -Encoding UTF8
        if (-not $t) { $ok = $false }
    }
    $log += [pscustomobject]@{ name = $name; ok = $ok; status = $code; url = $url; final = $final }
}
$log | Export-Csv (Join-Path $dir 'fetch-log.csv') -NoTypeInformation -Encoding UTF8
"Saved to $dir"
$log | Format-Table name, ok, status -AutoSize | Out-String
