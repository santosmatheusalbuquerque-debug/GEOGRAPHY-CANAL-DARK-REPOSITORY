<#
.SYNOPSIS
    Cria/atualiza o venv-mapa, baixa fontes OFL que faltarem e os dados-base do kit de mapas.
.DESCRIPTION
    Uso (na raiz do projeto):
        powershell -ExecutionPolicy Bypass -File scripts\instalar_kit_mapa.ps1
        powershell -ExecutionPolicy Bypass -File scripts\instalar_kit_mapa.ps1 -Demo
    Idempotente: nao recria o venv se ja existir; so instala o que falta.
#>
param(
    [switch]$Demo,
    [switch]$ForcarDados,
    [switch]$RecriarVenv
)

$ErrorActionPreference = 'Stop'
$Raiz = Split-Path -Parent $PSScriptRoot
$DataDir = Join-Path $env:USERPROFILE '.local\share\edit-labs-ai'
$Venv = Join-Path $DataDir 'venv-mapa'
$VenvPy = Join-Path $Venv 'Scripts\python.exe'
$KitDir = Join-Path $Raiz 'recursos\kit-mapa'
$FontesDir = Join-Path $Raiz 'recursos\fontes'

function Achar-Python312 {
    $cands = @(
        (Join-Path $env:LOCALAPPDATA 'Programs\Python\Python312\python.exe'),
        (Join-Path $env:ProgramFiles 'Python312\python.exe')
    )
    foreach ($c in $cands) { if (Test-Path $c) { return $c } }
    $py = Get-Command py -ErrorAction SilentlyContinue
    if ($py) {
        $out = & py -3.12 -c "import sys; print(sys.executable)" 2>$null
        if ($LASTEXITCODE -eq 0 -and $out -and (Test-Path $out.Trim())) { return $out.Trim() }
    }
    return $null
}

New-Item -ItemType Directory -Path $DataDir -Force | Out-Null
if ($RecriarVenv -and (Test-Path $Venv)) {
    Write-Host "[kit-mapa] removendo venv-mapa antigo..."
    Remove-Item -Recurse -Force $Venv
}

if (-not (Test-Path $VenvPy)) {
    $py312 = Achar-Python312
    if (-not $py312) {
        Write-Host "[kit-mapa] ERRO: Python 3.12 nao encontrado. Instale com: winget install Python.Python.3.12"
        exit 1
    }
    Write-Host "[kit-mapa] criando venv-mapa com $py312 ..."
    & $py312 -m venv $Venv
    if ($LASTEXITCODE -ne 0) { Write-Host "[kit-mapa] ERRO ao criar venv"; exit 1 }
}

Write-Host "[kit-mapa] instalando dependencias (requirements.txt)..."
& $VenvPy -m pip install --quiet --disable-pip-version-check -r (Join-Path $KitDir 'requirements.txt')
if ($LASTEXITCODE -ne 0) { Write-Host "[kit-mapa] ERRO no pip install"; exit 1 }

# Fontes OFL (Google Fonts) — baixa so o que faltar
$fontes = @{
    'Anton-Regular.ttf'             = 'https://raw.githubusercontent.com/google/fonts/main/ofl/anton/Anton-Regular.ttf'
    'BebasNeue-Regular.ttf'         = 'https://raw.githubusercontent.com/google/fonts/main/ofl/bebasneue/BebasNeue-Regular.ttf'
    'Oswald-variable.ttf'           = 'https://raw.githubusercontent.com/google/fonts/main/ofl/oswald/Oswald%5Bwght%5D.ttf'
    'Montserrat-variable.ttf'       = 'https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf'
    'Montserrat-Italic-variable.ttf'= 'https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/Montserrat-Italic%5Bwght%5D.ttf'
    'Inter-variable.ttf'            = 'https://raw.githubusercontent.com/google/fonts/main/ofl/inter/Inter%5Bopsz%2Cwght%5D.ttf'
}
$licencas = @{
    'Anton-OFL.txt'      = 'https://raw.githubusercontent.com/google/fonts/main/ofl/anton/OFL.txt'
    'BebasNeue-OFL.txt'  = 'https://raw.githubusercontent.com/google/fonts/main/ofl/bebasneue/OFL.txt'
    'Oswald-OFL.txt'     = 'https://raw.githubusercontent.com/google/fonts/main/ofl/oswald/OFL.txt'
    'Montserrat-OFL.txt' = 'https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/OFL.txt'
    'Inter-OFL.txt'      = 'https://raw.githubusercontent.com/google/fonts/main/ofl/inter/OFL.txt'
}
New-Item -ItemType Directory -Path $FontesDir -Force | Out-Null
foreach ($par in ($fontes.GetEnumerator() | Sort-Object Name)) {
    $dst = Join-Path $FontesDir $par.Key
    if (-not (Test-Path $dst) -or (Get-Item $dst).Length -lt 10000) {
        Write-Host "[kit-mapa] baixando fonte $($par.Key)..."
        Invoke-WebRequest -Uri $par.Value -OutFile $dst -UseBasicParsing -TimeoutSec 60
    }
}
foreach ($par in ($licencas.GetEnumerator() | Sort-Object Name)) {
    $dst = Join-Path $FontesDir $par.Key
    if (-not (Test-Path $dst)) {
        try { Invoke-WebRequest -Uri $par.Value -OutFile $dst -UseBasicParsing -TimeoutSec 60 } catch { Write-Host "[kit-mapa] aviso: falhou licenca $($par.Key)" }
    }
}
Write-Host "[kit-mapa] fontes ok em recursos\fontes"

# Dados-base (Natural Earth + IBGE)
$argsDados = @((Join-Path $KitDir 'baixar_dados.py'))
if ($ForcarDados) { $argsDados += '--forcar' }
$env:PYTHONUTF8 = '1'
& $VenvPy @argsDados
if ($LASTEXITCODE -ne 0) { Write-Host "[kit-mapa] ERRO ao baixar dados"; exit 1 }

if ($Demo) {
    Write-Host "[kit-mapa] gerando demo (pode baixar ~300 tiles na primeira vez)..."
    & $VenvPy (Join-Path $KitDir 'mapa_kit.py') demo
    if ($LASTEXITCODE -ne 0) { Write-Host "[kit-mapa] ERRO no demo"; exit 1 }
}

Write-Host "[kit-mapa] OK. Python do kit: $VenvPy"
exit 0
