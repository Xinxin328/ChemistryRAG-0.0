[CmdletBinding()]
param(
    [Parameter(Mandatory, Position = 0)]
    [ValidateSet('start', 'status', 'stop')]
    [string]$Action
)

$ErrorActionPreference = 'Stop'
$root = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..\..')).Path
$bin = Join-Path $root 'software\postgresql\Library\bin'
$data = Join-Path $root 'software\postgresql-data'
$pgCtl = Join-Path $bin 'pg_ctl.exe'
$pgIsReady = Join-Path $bin 'pg_isready.exe'
# Keep the open log outside the data directory that PostgreSQL syncs during recovery.
$log = Join-Path $root 'software\postgresql-server.log'

if (!(Test-Path -LiteralPath $pgCtl -PathType Leaf) -or
    !(Test-Path -LiteralPath (Join-Path $data 'PG_VERSION') -PathType Leaf)) {
    throw 'PostgreSQL binaries or the initialized project data directory are missing.'
}

. (Join-Path $root 'scripts\use_f_cache.ps1') | Out-Null
$originalPath = $env:Path
try {
    $env:Path = "$bin;$originalPath"
    switch ($Action) {
        'start' { & $pgCtl start -D $data -l $log -o '-h 127.0.0.1 -p 55432' -w }
        'status' { & $pgIsReady -h 127.0.0.1 -p 55432 -U compchem_local -d compchem -t 5 }
        'stop' { & $pgCtl stop -D $data -m fast -w }
    }
} finally {
    $env:Path = $originalPath
}
