# Gera dist\PuxaVideo\PuxaVideo.exe com tudo dentro (yt-dlp e ffmpeg na subpasta bin).
# Uso:  powershell -ExecutionPolicy Bypass -File build.ps1
$ErrorActionPreference = "Stop"
$raiz = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $raiz

python -m pip show pyinstaller *> $null
if ($LASTEXITCODE -ne 0) { python -m pip install pyinstaller }

if (-not (Test-Path "assets\puxavideo.ico")) { python ferramentas\gerar_icone.py }

# Fecha o app se estiver aberto, senão o .exe antigo fica travado.
Get-Process PuxaVideo -ErrorAction SilentlyContinue | Stop-Process -Force

python -m PyInstaller --noconfirm --clean --onedir --windowed `
    --name PuxaVideo `
    --icon assets\puxavideo.ico `
    --add-data "web;web" `
    --add-data "assets;assets" `
    --exclude-module yt_dlp --exclude-module curl_cffi --exclude-module Cryptodome `
    --exclude-module tkinter --exclude-module mutagen --exclude-module brotli `
    --distpath dist --workpath build `
    puxavideo.pyw
if ($LASTEXITCODE -ne 0) { throw "PyInstaller falhou" }

# Copia yt-dlp.exe e ffmpeg/ffprobe para dist\PuxaVideo\bin
$bin = "dist\PuxaVideo\bin"
New-Item -ItemType Directory -Force $bin | Out-Null

function Find-Binario($nome) {
    $cmd = Get-Command $nome -ErrorAction SilentlyContinue
    if ($cmd) {
        $item = Get-Item $cmd.Source
        if ($item.LinkType) { return $item.Target }   # atalho do winget aponta para o arquivo real
        return $item.FullName
    }
    $achado = Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages" -Recurse -Filter $nome -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($achado) { return $achado.FullName }
    throw "$nome não encontrado. Rode: winget install yt-dlp.yt-dlp"
}

foreach ($b in "yt-dlp.exe", "ffmpeg.exe", "ffprobe.exe") {
    $origem = Find-Binario $b
    Copy-Item $origem (Join-Path $bin $b) -Force
    Write-Host "  bin\$b  <=  $origem"
}

Copy-Item LICENSE, THIRD_PARTY_NOTICES.md "dist\PuxaVideo\" -Force

$mb = [math]::Round(((Get-ChildItem dist\PuxaVideo -Recurse | Measure-Object Length -Sum).Sum / 1MB), 0)
Write-Host "Pronto: $raiz\dist\PuxaVideo\PuxaVideo.exe  ($mb MB no total)" -ForegroundColor Green
