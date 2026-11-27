# Cria os atalhos do PuxaVídeo na Área de Trabalho e no Menu Iniciar.
# Uso: clique com o botão direito > "Executar com o PowerShell"  (ou rode:  powershell -ExecutionPolicy Bypass -File criar_atalho.ps1)
# Se o .exe já foi gerado (build.ps1), o atalho abre o .exe (não precisa de Python). Senão, abre o script com o Python.

$pasta = Split-Path -Parent $MyInvocation.MyCommand.Path
$exe = Join-Path $pasta "dist\PuxaVideo\PuxaVideo.exe"
$script = Join-Path $pasta "puxavideo.pyw"
$icone = Join-Path $pasta "assets\puxavideo.ico"

if (Test-Path $exe) {
    $alvo = $exe; $args_ = ""; $dir = Split-Path $exe; $icone = $exe
} else {
    $pythonw = (Get-Command pythonw.exe -ErrorAction SilentlyContinue | Where-Object { $_.Source -notlike "*WindowsApps*" } | Select-Object -First 1).Source
    if (-not $pythonw) {
        Write-Host "Python não encontrado. Gere o .exe com build.ps1 ou instale: winget install Python.Python.3.13" -ForegroundColor Red
        exit 1
    }
    if (-not (Get-Command yt-dlp -ErrorAction SilentlyContinue)) {
        Write-Host "yt-dlp não encontrado. Instalando pelo winget..." -ForegroundColor Yellow
        winget install --id yt-dlp.yt-dlp -e --accept-source-agreements --accept-package-agreements
    }
    if (-not (Test-Path $icone)) { & ($pythonw -replace 'pythonw.exe$', 'python.exe') (Join-Path $pasta "ferramentas\gerar_icone.py") }
    $alvo = $pythonw; $args_ = "`"$script`""; $dir = $pasta
}

$shell = New-Object -ComObject WScript.Shell
$destinos = @(
    [Environment]::GetFolderPath("Desktop"),
    (Join-Path ([Environment]::GetFolderPath("StartMenu")) "Programs")
)
foreach ($d in $destinos) {
    $lnk = $shell.CreateShortcut((Join-Path $d "PuxaVídeo.lnk"))
    $lnk.TargetPath = $alvo
    $lnk.Arguments = $args_
    $lnk.WorkingDirectory = $dir
    $lnk.IconLocation = "$icone,0"
    $lnk.Description = "Baixar vídeos do TikTok, Instagram, YouTube e outros"
    $lnk.Save()
    Write-Host "Atalho criado: $d\PuxaVídeo.lnk  ->  $alvo" -ForegroundColor Green
}
