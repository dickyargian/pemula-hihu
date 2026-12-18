<#
.SYNOPSIS
    Setup otomatis paket Pemula Hihu (Antigravity S2 Starter Pack) di Windows.
#>
[CmdletBinding()]
param(
    [switch]$SkipPath
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$GeminiRoot = Join-Path $env:USERPROFILE ".gemini"
$ConfigDir = Join-Path $GeminiRoot "config"
$AntigravityDir = Join-Path $GeminiRoot "antigravity"

$TargetSkills = Join-Path $ConfigDir "skills"
$TargetRules = Join-Path $ConfigDir "rules"
$TargetVault = Join-Path $AntigravityDir "skills-vault"
$TargetBin = Join-Path $AntigravityDir "bin"
$TargetObsidian = Join-Path $env:USERPROFILE "ObsidianVault"

Write-Host "=== Pemula Hihu: Antigravity Setup ===" -ForegroundColor Cyan

# 1. Buat direktori tujuan
foreach ($dir in @($TargetSkills, $TargetRules, $TargetVault, $TargetBin)) {
    if (-not (Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
    }
}

# 2. Salin skills aktif
Write-Host "[1/5] Menyalin active skills..." -ForegroundColor Yellow
Copy-Item -Path (Join-Path $RepoRoot "skills\*") -Destination $TargetSkills -Recurse -Force

# 3. Salin skills-vault (on-demand)
Write-Host "[2/5] Menyalin skills-vault..." -ForegroundColor Yellow
Copy-Item -Path (Join-Path $RepoRoot "skills-vault\*") -Destination $TargetVault -Recurse -Force

# 4. Salin rules
Write-Host "[3/5] Menyalin modular rules..." -ForegroundColor Yellow
Copy-Item -Path (Join-Path $RepoRoot "rules\*") -Destination $TargetRules -Force

# 5. Salin bin scripts
Write-Host "[4/5] Menyalin skrip CLI ke $TargetBin..." -ForegroundColor Yellow
Copy-Item -Path (Join-Path $RepoRoot "bin\*") -Destination $TargetBin -Force

# 6. Siapkan struktur ObsidianVault kosong (tidak menimpa catatan yang sudah ada)
Write-Host "[5/5] Menyiapkan ObsidianVault PARA di $TargetObsidian..." -ForegroundColor Yellow
$paraFolders = @("00-Index","01-Projects","02-Deep-Research","03-Architecture","04-AI-Learnings","05-Daily-Logs","10-Projects")
foreach ($f in $paraFolders) {
    $p = Join-Path $TargetObsidian $f
    if (-not (Test-Path $p)) {
        New-Item -ItemType Directory -Path $p -Force | Out-Null
    }
}
$homeMd = Join-Path $TargetObsidian "00-Index\Home.md"
if (-not (Test-Path $homeMd)) {
    Copy-Item -Path (Join-Path $RepoRoot "obsidian-template\00-Index\Home.md") -Destination $homeMd
}

# 7. Tambahkan bin ke User PATH jika belum ada
if (-not $SkipPath) {
    $userPath = [Environment]::GetEnvironmentVariable("Path", "User")
    if ($userPath -notlike "*$TargetBin*") {
        $newPath = if ([string]::IsNullOrWhiteSpace($userPath)) { $TargetBin } else { "$userPath;$TargetBin" }
        [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
        Write-Host "Ditambahkan ke User PATH: $TargetBin (restart terminal agar aktif)" -ForegroundColor Green
    }
}

# 8. Inisialisasi RTK jika sudah terpasang
if (Get-Command rtk -ErrorAction SilentlyContinue) {
    Write-Host "Menjalankan rtk init --agent antigravity..." -ForegroundColor Cyan
    rtk init --agent antigravity
} else {
    Write-Host "Catatan: 'rtk' belum terpasang. Lihat README.md untuk cara instalasi RTK & CLI tools." -ForegroundColor DarkYellow
}

Write-Host "`nSetup selesai! Silakan restart terminal & Antigravity." -ForegroundColor Green
