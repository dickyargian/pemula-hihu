<#
.SYNOPSIS
    Setup otomatis paket Pemula Hihu (Antigravity S2 Starter Pack) di Windows — mode Terima Jadi.
.DESCRIPTION
    Menyalin active skills, skills-vault, modular rules, CLI tools, global GEMINI.md,
    menyiapkan ObsidianVault (PARA), mendaftarkan auto-sync Python ke Windows Task Scheduler
    (berjalan senyap tiap 5 menit, 0 token), menambahkan PATH, dan menjalankan verifikasi.
#>
[CmdletBinding()]
param(
    [switch]$SkipPath,
    [switch]$SkipAutoSyncTask,
    [switch]$InstallPythonDeps,
    [switch]$ForceGlobalGemini,
    [int]$AutoSyncMinutes = 5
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
$TargetGlobalGemini = Join-Path $GeminiRoot "GEMINI.md"

Write-Host "=====================================================" -ForegroundColor Cyan
Write-Host "  Pemula Hihu — Antigravity S2 Starter Pack (Setup)  " -ForegroundColor Cyan
Write-Host "=====================================================" -ForegroundColor Cyan

# 1. Buat direktori tujuan
foreach ($dir in @($GeminiRoot, $ConfigDir, $AntigravityDir, $TargetSkills, $TargetRules, $TargetVault, $TargetBin)) {
    if (-not (Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
    }
}

# 2. Salin skills aktif
Write-Host "[1/8] Menyalin 75 active skills ke $TargetSkills..." -ForegroundColor Yellow
Copy-Item -Path (Join-Path $RepoRoot "skills\*") -Destination $TargetSkills -Recurse -Force

# 3. Salin skills-vault (on-demand)
Write-Host "[2/8] Menyalin 20 skills-vault (on-demand) ke $TargetVault..." -ForegroundColor Yellow
Copy-Item -Path (Join-Path $RepoRoot "skills-vault\*") -Destination $TargetVault -Recurse -Force

# 4. Salin modular rules
Write-Host "[3/8] Menyalin modular rules ke $TargetRules..." -ForegroundColor Yellow
Copy-Item -Path (Join-Path $RepoRoot "rules\*") -Destination $TargetRules -Force

# 5. Salin bin scripts
Write-Host "[4/8] Menyalin 28 skrip CLI ke $TargetBin..." -ForegroundColor Yellow
Copy-Item -Path (Join-Path $RepoRoot "bin\*") -Destination $TargetBin -Force

# 6. Pasang Global GEMINI.md (agar Auto-Superpowers, Auto-Agent-Reach, & Obsidian aktif otomatis)
Write-Host "[5/8] Menyiapkan Global GEMINI.md di $TargetGlobalGemini..." -ForegroundColor Yellow
$TemplateGemini = Join-Path $RepoRoot "GEMINI_GLOBAL_TEMPLATE.md"
if (Test-Path $TemplateGemini) {
    if (-not (Test-Path $TargetGlobalGemini)) {
        Copy-Item -Path $TemplateGemini -Destination $TargetGlobalGemini -Force
        Write-Host "      Global GEMINI.md berhasil dipasang." -ForegroundColor Green
    } elseif ($ForceGlobalGemini) {
        $backupPath = "$TargetGlobalGemini.bak.$(Get-Date -Format 'yyyyMMdd-HHmmss')"
        Copy-Item -Path $TargetGlobalGemini -Destination $backupPath -Force
        Copy-Item -Path $TemplateGemini -Destination $TargetGlobalGemini -Force
        Write-Host "      Global GEMINI.md diperbarui (backup lama: $backupPath)." -ForegroundColor Green
    } else {
        Write-Host "      Global GEMINI.md sudah ada (dilewati agar tidak menimpa aturan lama; gunakan -ForceGlobalGemini jika ingin mengganti)." -ForegroundColor DarkYellow
    }
}

# 7. Tambahkan bin ke User PATH & sesi saat ini
Write-Host "[6/8] Mengatur User PATH untuk CLI tools..." -ForegroundColor Yellow
if (-not $SkipPath) {
    $userPath = [Environment]::GetEnvironmentVariable("Path", "User")
    if ($userPath -notlike "*$TargetBin*") {
        $newPath = if ([string]::IsNullOrWhiteSpace($userPath)) { $TargetBin } else { "$userPath;$TargetBin" }
        [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
        Write-Host "      Ditambahkan ke User PATH: $TargetBin" -ForegroundColor Green
    } else {
        Write-Host "      $TargetBin sudah terdaftar di User PATH." -ForegroundColor Green
    }
}
if ($env:Path -notlike "*$TargetBin*") {
    $env:Path = "$TargetBin;$env:Path"
}

# 8. Siapkan ObsidianVault PARA & Auto-Sync Python background task
Write-Host "[7/8] Menyiapkan ObsidianVault & Obsidian Auto-Sync (Python)..." -ForegroundColor Yellow
$paraFolders = @("00-Index","01-Projects","02-Deep-Research","03-Architecture","04-AI-Learnings","05-Daily-Logs","10-Projects")
foreach ($f in $paraFolders) {
    $p = Join-Path $TargetObsidian $f
    if (-not (Test-Path $p)) {
        New-Item -ItemType Directory -Path $p -Force | Out-Null
    }
}

$pythonCmd = Get-Command python -ErrorAction SilentlyContinue
if ($pythonCmd) {
    $bridgeScript = Join-Path $TargetBin "obsidian_bridge.py"
    $autoSyncScript = Join-Path $TargetBin "obsidian_autosync.py"

    & python $bridgeScript init $TargetObsidian | Out-Host

    if (-not $SkipAutoSyncTask) {
        Write-Host "      Mendaftarkan Windows Scheduled Task (auto-sync tiap $AutoSyncMinutes menit, senyap, 0 token)..." -ForegroundColor Cyan
        & python $autoSyncScript install-task --minutes $AutoSyncMinutes | Out-Host
        & python $autoSyncScript sync | Out-Host
    } else {
        Write-Host "      Pendaftaran Scheduled Task dilewati (-SkipAutoSyncTask)." -ForegroundColor DarkYellow
    }

    if ($InstallPythonDeps) {
        Write-Host "      Menginstall paket Python pendukung (graphify, gitingest, arxiv, requests, python-docx, pypdf, openpyxl)..." -ForegroundColor Cyan
        & python -m pip install --upgrade graphify gitingest arxiv requests python-docx pypdf openpyxl | Out-Host
    }
} else {
    $homeMd = Join-Path $TargetObsidian "00-Index\Home.md"
    if (-not (Test-Path $homeMd)) {
        Copy-Item -Path (Join-Path $RepoRoot "obsidian-template\00-Index\Home.md") -Destination $homeMd
    }
    Write-Host "      [PERINGATAN] Python tidak ditemukan di PATH. Install Python 3.11+ lalu jalankan:" -ForegroundColor Red
    Write-Host "      obsidian-bridge init" -ForegroundColor DarkYellow
    Write-Host "      obsidian-autosync install-task --minutes 5" -ForegroundColor DarkYellow
}

# Inisialisasi RTK jika sudah terpasang
if (Get-Command rtk -ErrorAction SilentlyContinue) {
    Write-Host "      RTK terdeteksi! Menjalankan rtk init --agent antigravity..." -ForegroundColor Cyan
    rtk init --agent antigravity | Out-Host
} else {
    Write-Host "      Catatan: 'rtk' (penghemat token opsional) belum terpasang. Lihat README.md jika ingin menambahkannya." -ForegroundColor DarkYellow
}

# 9. Verifikasi Cepat
Write-Host "`n[8/8] Verifikasi hasil instalasi..." -ForegroundColor Yellow
if ($pythonCmd) {
    Write-Host "--- Skill Router ---" -ForegroundColor Cyan
    & python (Join-Path $TargetBin "skill_router.py") list | Out-Host

    Write-Host "--- Obsidian Bridge ---" -ForegroundColor Cyan
    & python (Join-Path $TargetBin "obsidian_bridge.py") status | Out-Host

    Write-Host "--- Obsidian Auto-Sync ---" -ForegroundColor Cyan
    & python (Join-Path $TargetBin "obsidian_autosync.py") status | Out-Host
}

Write-Host "`n=====================================================" -ForegroundColor Green
Write-Host "  SETUP SELESAI! Restart Antigravity agar semua aktif." -ForegroundColor Green
Write-Host "=====================================================" -ForegroundColor Green
