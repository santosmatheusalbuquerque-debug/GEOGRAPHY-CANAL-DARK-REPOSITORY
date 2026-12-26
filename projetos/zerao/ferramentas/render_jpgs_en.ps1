$ErrorActionPreference = 'Continue'
Set-Location (Split-Path (Split-Path (Split-Path $PSScriptRoot)))
$py = "ferramentas\.venv\Scripts\python.exe"
$r = "projetos\zerao\ferramentas\render_en.py"
$fd = "$env:USERPROFILE\zerao_frames_en"; $env:ZERAO_FRAMES = $fd; $env:OPENBLAS_NUM_THREADS = "1"; $env:OMP_NUM_THREADS = "1"
$ff = "ferramentas\bin\ffmpeg.exe"
$TOTAL = 924; $passo = 20
for ($a = 0; $a -lt $TOTAL; $a += $passo) {
    $b = [Math]::Min($a + $passo, $TOTAL)
    for ($k = 1; $k -le 40; $k++) {
        $faltam = ($b - $a) - (Get-ChildItem $fd\f_*.jpg -ErrorAction SilentlyContinue | Where-Object { [int]$_.BaseName.Substring(2) -ge $a -and [int]$_.BaseName.Substring(2) -lt $b }).Count
        if ($faltam -le 0) { break }
        & $py $r --jpgs "$a,$b" *> "projetos\zerao\previa2\log_jpg_$a.txt"; if ($LASTEXITCODE -ne 0) { Start-Sleep 2 }
    }
    $cont = (Get-ChildItem $fd\f_*.jpg -ErrorAction SilentlyContinue).Count
    "faixa $a-$b tentativas $k | total $cont"
    if ($k -gt 40) { "ABORTADO na faixa $a"; exit 1 }
}
if ((Get-ChildItem $fd\f_*.jpg).Count -ne $TOTAL) { "faltam quadros"; exit 1 }
& $ff -y -loglevel error -framerate 30 -i "$fd\f_%04d.jpg" -c:v libx264 -preset medium -crf 18 -threads 1 -x264-params threads=1 -pix_fmt yuv420p -movflags +faststart "projetos\zerao\previa2\video_mudo_en.mp4"
if ($LASTEXITCODE -ne 0) { "encode falhou"; exit 1 }
& $ff -y -loglevel error -threads 1 -i "projetos\zerao\previa2\video_mudo_en.mp4" -i "projetos\zerao\som_en\mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart "projetos\zerao\entrega\zerao_en.mp4"
if ($LASTEXITCODE -ne 0) { "mux falhou"; exit 1 }
& "ferramentas\bin\ffprobe.exe" -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "projetos\zerao\entrega\zerao_en.mp4"
& "ferramentas\bin\ffprobe.exe" -v error -show_entries format=duration -of csv=p=0 "projetos\zerao\entrega\zerao_en.mp4"
"tam MB: " + [int]((Get-Item "projetos\zerao\entrega\zerao_en.mp4").Length / 1MB)
