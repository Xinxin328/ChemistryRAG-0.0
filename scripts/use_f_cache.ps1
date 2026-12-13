# Use F-drive caches in this PowerShell process and its child processes.
# Usage:   . .\scripts\use_f_cache.ps1
# Restore: . .\scripts\use_f_cache.ps1 -Restore
# This script does not change user/machine environment variables or install packages.
[CmdletBinding()]
param(
    [switch]$Restore
)

$corpusCacheState = Get-Variable -Name CorpusKnowledgeBaseCacheState -Scope Global -ErrorAction SilentlyContinue
if ($Restore) {
    if ($null -eq $corpusCacheState) {
        Write-Host 'No project cache settings to restore in this PowerShell process.'
        return
    }

    foreach ($corpusCacheName in $corpusCacheState.Value.Keys) {
        [Environment]::SetEnvironmentVariable(
            $corpusCacheName, $corpusCacheState.Value[$corpusCacheName], 'Process'
        )
    }
    Remove-Variable -Name CorpusKnowledgeBaseCacheState -Scope Global
    Write-Host 'Previous process environment restored. Cached files remain on F:.'
    return
}

$corpusProjectRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$corpusCacheRoot = Join-Path $corpusProjectRoot '.cache'
if ([IO.Path]::GetPathRoot($corpusCacheRoot) -ine 'F:\') {
    throw 'This cache setup requires the project to be located on F:.'
}

$corpusCachePaths = [ordered]@{
    PIP_CACHE_DIR = Join-Path $corpusCacheRoot 'pip'
    HF_HOME = Join-Path $corpusCacheRoot 'huggingface'
    HF_HUB_CACHE = Join-Path $corpusCacheRoot 'huggingface\hub'
    HF_XET_CACHE = Join-Path $corpusCacheRoot 'huggingface\xet'
    TORCH_HOME = Join-Path $corpusCacheRoot 'torch'
    CUDA_CACHE_PATH = Join-Path $corpusCacheRoot 'cuda'
    TEMP = Join-Path $corpusCacheRoot 'tmp'
    TMP = Join-Path $corpusCacheRoot 'tmp'
    TMPDIR = Join-Path $corpusCacheRoot 'tmp'
}

foreach ($corpusCacheDirectory in ($corpusCachePaths.Values | Select-Object -Unique)) {
    New-Item -ItemType Directory -Path $corpusCacheDirectory -Force -ErrorAction Stop | Out-Null
}

# Preserve the original values on the first invocation, including absent variables.
if ($null -eq $corpusCacheState) {
    $corpusPreviousCacheValues = @{}
    foreach ($corpusCacheName in $corpusCachePaths.Keys) {
        $corpusPreviousCacheValues[$corpusCacheName] = [Environment]::GetEnvironmentVariable(
            $corpusCacheName, 'Process'
        )
    }
    Set-Variable -Name CorpusKnowledgeBaseCacheState -Scope Global -Value $corpusPreviousCacheValues
}

foreach ($corpusCacheName in $corpusCachePaths.Keys) {
    [Environment]::SetEnvironmentVariable($corpusCacheName, $corpusCachePaths[$corpusCacheName], 'Process')
}

Write-Host 'Project caches and installation temporary files now use F: in this PowerShell process.'
$corpusCachePaths.GetEnumerator() | ForEach-Object {
    [PSCustomObject]@{Variable = $_.Key; Path = $_.Value}
}
