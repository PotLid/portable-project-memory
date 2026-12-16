# User-local Beads CLI only. Run in PowerShell on Windows.
[CmdletBinding()]
param(
    [Parameter(Mandatory)][ValidatePattern('\A[0-9]+\.[0-9]+\.[0-9]+\z')][string]$Version,
    [ValidateNotNullOrEmpty()][string]$OfflineDirectory,
    [string]$BinDirectory = (Join-Path $HOME '.local\bin')
)
$ErrorActionPreference = 'Stop'
if ($env:OS -ne 'Windows_NT') { throw 'Use install-bd.sh on macOS/Linux.' }
if (Get-Command bd -ErrorAction SilentlyContinue) {
    Write-Output 'Existing bd on PATH. Left unchanged. Check bd --version.'
    return
}
# Windows PowerShell 5.1 lacks IsPathFullyQualified. Reject drive-relative paths there too.
$absolute = if ($PSVersionTable.PSVersion.Major -ge 6) {
    [IO.Path]::IsPathFullyQualified($BinDirectory)
} else {
    $BinDirectory -match '^(?:[a-z]:[\\/]|\\\\[^\\/]+[\\/][^\\/]+(?:[\\/]|$))'
}
if (-not $absolute) { throw 'Specify a fully qualified bin directory.' }
$target = Join-Path $BinDirectory 'bd.exe'
if (Test-Path -LiteralPath $target) { throw "Destination occupied. Check $target and PATH." }
$cpu = if ($env:PROCESSOR_ARCHITEW6432) { $env:PROCESSOR_ARCHITEW6432 } else { $env:PROCESSOR_ARCHITECTURE }
$arch = switch ($cpu) {
    'AMD64' { 'amd64' }
    'ARM64' { Write-Warning 'Check embedded Dolt support before use. See INSTALL.md.'; 'arm64' }
    default { throw 'Unsupported architecture. See INSTALL.md.' }
}
$asset = "beads_${Version}_windows_${arch}.zip"
$entries = @(Get-Content -LiteralPath (Join-Path $PSScriptRoot 'beads.sha256') |
    Where-Object { ($_ -split '\s+')[1] -ceq $asset })
if ($entries.Count -ne 1) { throw "Expected one SHA-256 pin for $asset. Check tools/beads.sha256." }
$expected = ($entries[0] -split '\s+')[0]
if ($expected -notmatch '\A[0-9a-f]{64}\z') { throw "Invalid SHA-256 for $asset" }
$url = "https://github.com/gastownhall/beads/releases/download/v$Version/$asset"
[void][IO.Directory]::CreateDirectory($BinDirectory)
$tmp = Join-Path $BinDirectory ('.bd-' + [Guid]::NewGuid().ToString('N'))
[void][IO.Directory]::CreateDirectory($tmp)
try {
    $file = Join-Path $tmp 'download.zip'
    if ($PSBoundParameters.ContainsKey('OfflineDirectory')) {
        Copy-Item -LiteralPath (Join-Path $OfflineDirectory $asset) -Destination $file
    } elseif (Get-Command curl.exe -ErrorAction SilentlyContinue) {
        curl.exe -q -fsSL --proto '=https' --proto-redir '=https' --retry 2 --max-time 300 -o $file $url
        if ($LASTEXITCODE -ne 0) { throw 'Download failed.' }
    } else {
        Invoke-WebRequest -UseBasicParsing -Uri $url -OutFile $file
    }
    if ((Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -ne $expected) {
        throw "SHA-256 mismatch for $asset. No executable installed."
    }
    $out = Join-Path $tmp 'extracted'
    Expand-Archive -LiteralPath $file -DestinationPath $out
    [IO.File]::Move((Join-Path $out 'bd.exe'), $target)
    Write-Output "Verified $asset and installed $target. Check version and PATH before use."
} finally {
    Remove-Item -LiteralPath $tmp -Recurse -Force
}
