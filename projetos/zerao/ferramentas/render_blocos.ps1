$ErrorActionPreference = 'Continue'
Set-Location (Split-Path (Split-Path (Split-Path $PSScriptRoot)))
$py = "ferramentas\.venv\Scripts\python.exe"
$r = "projetos\zerao\ferramentas\render.py"
$out = "projetos\zerao\previa2"
$ff = "ferramentas\bin\ffmpeg.exe"
$N = 966; $passo = 161
$lista = @()
for ($a = 0; $a -lt $N; $a += $passo) {
    $b = [Math]::Min($a + $passo, $N); $nome = ("bloco_{0:D3}.mp4" -f $a); $lista += $nome
    if (Test-Path "$out\$nome") { continue }
    for ($k = 1; $k -le 2; $k++) {
        & $py $r --video --faixa "$a,$b" --saida $nome *> "$out\log_$a.txt"
        if ($LASTEXITCODE -eq 0) { break }
        "bloco $a falhou (tentativa $k)"; Get-Content "$out\log_$a.txt" | Select-Object -Last 3
    }
    "bloco $a-$b ok"
}
$lista | ForEach-Object { "file '$_'" } | Set-Content -Encoding ascii "$out\blocos.txt"
& $ff -y -loglevel error -threads 1 -f concat -safe 0 -i "$out\blocos.txt" -c copy "$out\video_mudo.mp4"
& $ff -y -loglevel error -i "$out\video_mudo.mp4" -i "projetos\zerao\som\mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart "projetos\zerao\entrega\zerao.mp4"
& "ferramentas\bin\ffprobe.exe" -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "projetos\zerao\entrega\zerao.mp4"
& "ferramentas\bin\ffprobe.exe" -v error -show_entries format=duration -of csv=p=0 "projetos\zerao\entrega\zerao.mp4"
& $ff -i "projetos\zerao\entrega\zerao.mp4" -af ebur128=peak=true -f null - 2>&1 | Select-String 'I:|Peak:' | Select -Last 2
"tam MB: " + [int]((Get-Item "projetos\zerao\entrega\zerao.mp4").Length / 1MB)
