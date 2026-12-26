<#
.SYNOPSIS
    Verifica o ambiente do projeto (ferramentas, venvs, fontes, dados, rede, referencias).
.DESCRIPTION
    Uso (na raiz do projeto):
        powershell -ExecutionPolicy Bypass -File scripts\verificar_ambiente.ps1
    Codigo de saida 0 se nada critico faltar; 1 se faltar item critico.
#>
$Raiz = Split-Path -Parent $PSScriptRoot
$DataDir = Join-Path $env:USERPROFILE '.local\share\edit-labs-ai'
$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')
$global:falhas = 0
$global:avisos = 0

function Ok([string]$nome, [string]$det)    { Write-Host ("[ ok ] {0,-32} {1}" -f $nome, $det) }
function Falha([string]$nome, [string]$det) { Write-Host ("[FALHA] {0,-32} {1}" -f $nome, $det); $global:falhas++ }
function Aviso([string]$nome, [string]$det) { Write-Host ("[aviso] {0,-32} {1}" -f $nome, $det); $global:avisos++ }

function Testar-Cmd {
    param([string]$Exe, [string]$Argumentos, [string]$Rotulo)
    try {
        $g = Get-Command $Exe -ErrorAction SilentlyContinue
        if (-not $g) { Falha $Rotulo "nao encontrado no PATH"; return }
        $out = & $Exe $Argumentos 2>&1
        $code = $LASTEXITCODE
        $linhas = @($out | ForEach-Object { $_.ToString().Trim() } | Where-Object { $_ -ne '' })
        $primeira = ''
        if ($linhas.Count -gt 0) { $primeira = $linhas[0] }
        if ($code -eq 0 -or $null -eq $code) { Ok $Rotulo $primeira } else { Falha $Rotulo "codigo $code ($primeira)" }
    } catch { Falha $Rotulo "erro ao executar: $($_.Exception.Message)" }
}

function Rodar-Python {
    param([string]$Py, [string]$Codigo, [string]$Rotulo, [string]$Dica)
    try {
        $out = & $Py -c $Codigo 2>&1
        $code = $LASTEXITCODE
        $linhas = @($out | ForEach-Object { $_.ToString().Trim() } | Where-Object { $_ -ne '' })
        $primeira = ''
        if ($linhas.Count -gt 0) { $primeira = $linhas[0] }
        if ($code -eq 0) { Ok $Rotulo $primeira } else { Falha $Rotulo "$Dica" }
    } catch { Falha $Rotulo "erro: $($_.Exception.Message)" }
}

Write-Host "== Ferramentas do sistema =="
$py312out = $null
try {
    $py312out = & py -3.12 -c "import sys; print(sys.version.split()[0], sys.executable)" 2>&1
    if ($LASTEXITCODE -eq 0 -and $py312out) { Ok 'Python 3.12 (py -3.12)' (($py312out | Out-String).Trim()) }
    else { Falha 'Python 3.12 (py -3.12)' 'instale: winget install Python.Python.3.12' }
} catch { Falha 'Python 3.12 (py -3.12)' 'py launcher nao encontrado; instale Python.Python.3.12' }
Testar-Cmd 'ffmpeg'  '-version' 'ffmpeg'
Testar-Cmd 'ffprobe' '-version' 'ffprobe'
Testar-Cmd 'yt-dlp'  '--version' 'yt-dlp'
Testar-Cmd 'deno'    '--version' 'deno'
Testar-Cmd 'git'     '--version' 'git'
$bash = Join-Path $env:ProgramFiles 'Git\bin\bash.exe'
if (Test-Path $bash) { Ok 'Git Bash' $bash } else { Falha 'Git Bash' 'esperado em Program Files\Git\bin\bash.exe' }

Write-Host ""
Write-Host "== Plugin e OpenCode =="
if (Test-Path (Join-Path $Raiz '.opencode\edit-labs-ai\skills')) { Ok 'plugin edit-labs-ai' '.opencode/edit-labs-ai' } else { Falha 'plugin edit-labs-ai' 'pasta ausente' }
$cfg = Join-Path $Raiz '.opencode\opencode.json'
if (Test-Path $cfg) { Ok 'opencode.json' ((Get-Content $cfg -Raw) -replace '\s+', ' ') } else { Falha 'opencode.json' 'ausente' }
$nAg = (Get-ChildItem (Join-Path $Raiz '.opencode\agents') -Filter 'edit-labs-ai-*.md' -ErrorAction SilentlyContinue).Count
if ($nAg -eq 11) { Ok 'subagentes portados' '11 em .opencode/agents' } else { Aviso 'subagentes portados' "$nAg de 11" }

Write-Host ""
Write-Host "== Venvs (C:\Users\<voce>\.local\share\edit-labs-ai) =="
foreach ($v in @('venv-corte','venv-motion','venv-colagem','venv-mapa')) {
    $py = Join-Path $DataDir "$v\Scripts\python.exe"
    if (Test-Path $py) { Ok $v 'existe' } else {
        if ($v -eq 'venv-mapa') { Falha $v 'rode scripts\instalar_kit_mapa.ps1' } else { Falha $v 'rode editlabs-setup --colagem --recorte' }
    }
}
$pyMapa = Join-Path $DataDir 'venv-mapa\Scripts\python.exe'
if (Test-Path $pyMapa) {
    Rodar-Python $pyMapa "import numpy, PIL, cv2, requests, mercantile, shapely, pyproj, matplotlib, geopandas; print('numpy', numpy.__version__, '| pillow', PIL.__version__, '| cv2', cv2.__version__, '| geopandas', geopandas.__version__)" 'imports venv-mapa' 'rode scripts\instalar_kit_mapa.ps1'
}
$pyCol = Join-Path $DataDir 'venv-colagem\Scripts\python.exe'
if (Test-Path $pyCol) {
    Rodar-Python $pyCol "import rembg, numpy, cv2, PIL; print('rembg', rembg.__version__, '| numpy', numpy.__version__, '| cv2', cv2.__version__)" 'imports venv-colagem' 'veja docs/03-AMBIENTE-E-SETUP.md (secao rembg)'
}
if (Test-Path (Join-Path $env:USERPROFILE '.u2net\u2net.onnx')) { Ok 'modelo rembg (u2net)' 'em ~/.u2net/u2net.onnx' } else { Aviso 'modelo rembg (u2net)' 'baixa sozinho no 1o recorte (~168 MB)' }

Write-Host ""
Write-Host "== Kit de mapas =="
$nFontes = (Get-ChildItem (Join-Path $Raiz 'recursos\fontes') -Filter '*.ttf' -ErrorAction SilentlyContinue).Count
if ($nFontes -ge 6) { Ok 'fontes OFL' "$nFontes .ttf em recursos/fontes" } else { Falha 'fontes OFL' "$nFontes de 6" }
foreach ($arq in @('paises_50m.geojson','brasil_ufs.geojson')) {
    $p = Join-Path $Raiz "recursos\kit-mapa\dados\$arq"
    if (Test-Path $p) { Ok "dado $arq" "$([math]::Round((Get-Item $p).Length/1KB)) KB" } else { Falha "dado $arq" 'rode scripts\instalar_kit_mapa.ps1' }
}
$demo = Join-Path $Raiz 'recursos\kit-mapa\exemplos\demo_sulamerica.png'
if (Test-Path $demo) { Ok 'demo do kit' 'recursos/kit-mapa/exemplos/demo_sulamerica.png' } else { Aviso 'demo do kit' 'rode: mapa_kit.py demo' }

Write-Host ""
Write-Host "== Rede (fontes de imagem) =="
foreach ($par in @(@('EOX s2cloudless', 'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless-2020_3857/default/g/5/8/13.jpg'), @('Esri World Imagery', 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/5/13/8'))) {
    try {
        $r = Invoke-WebRequest -Uri $par[1] -Method Head -TimeoutSec 20 -UseBasicParsing
        if ($r.StatusCode -eq 200) { Ok $par[0] 'HTTP 200' } else { Aviso $par[0] "HTTP $($r.StatusCode)" }
    } catch { Aviso $par[0] 'sem resposta agora (pode ser bloqueio temporario)' }
}

Write-Host ""
Write-Host "== Conteudo do repositorio =="
foreach ($par in @(@('referencias/outro-mapa (4 Shorts)', 'referencias\youtube\outro-mapa'), @('time (regua + 4 refs)', 'time'), @('narracoes Bir Tawil (rascunho)', 'narracoes'), @('projetos', 'projetos'), @('mapa_kit.py + demo', 'recursos\kit-mapa\exemplos'))) {
    $p = Join-Path $Raiz $par[1]
    if (Test-Path $p) { Ok $par[0] 'presente' } else { Aviso $par[0] 'ausente' }
}

Write-Host ""
Write-Host ("Resumo: {0} falha(s), {1} aviso(s)." -f $global:falhas, $global:avisos)
if ($global:falhas -gt 0) { exit 1 } else { exit 0 }
