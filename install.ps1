Write-Host "====================================="
Write-Host "        osintx PowerShell Installer"
Write-Host "====================================="
Write-Host ""

$installDir = "$env:USERPROFILE\osintx"
$exePath = Join-Path (Get-Location) "osintx.exe"

if (-not (Test-Path $exePath)) {
    Write-Host "ERROR: osintx.exe not found in this folder." -ForegroundColor Red
    Write-Host "Keep install.ps1 and osintx.exe in the SAME folder."
    exit
}

Write-Host "Creating installation directory..."
if (-not (Test-Path $installDir)) {
    New-Item -ItemType Directory -Path $installDir | Out-Null
}

Write-Host "Copying osintx.exe..."
Copy-Item $exePath "$installDir\osintx.exe" -Force

Write-Host "Adding osintx to PATH (user-level)..."
$oldPath = [Environment]::GetEnvironmentVariable("PATH", "User")
if ($oldPath -notlike "*$installDir*") {
    [Environment]::SetEnvironmentVariable(
        "PATH",
        "$oldPath;$installDir",
        "User"
    )
}

Write-Host ""
Write-Host "====================================="
Write-Host "osintx installed successfully!" -ForegroundColor Green
Write-Host "====================================="
Write-Host ""
Write-Host "IMPORTANT:"
Write-Host "1. Close this window"
Write-Host "2. Close all terminals"
Write-Host "3. Open a NEW terminal"
Write-Host ""
Write-Host "Then run:"
Write-Host "  osintx -u username --all"
