# 03 — Ambiente e setup (Windows / PowerShell)

> O repositório é autossuficiente em **texto, dados, fontes, referências e código**. O que fica
> **fora dele** são programas, ambientes Python (venvs) e caches — todos recriáveis com os
> comandos abaixo. Este doc registra o que já está instalado nesta máquina e o passo a passo para
> uma máquina nova (ou para quando algo quebrar).
>
> Neste projeto o caminho tem espaços e acento (`Projeto Padrão\meu canal`). **Sempre use aspas**
> nos caminhos no PowerShell. Se algo reclamar de caminho longo, copie o projeto para um caminho
> curto (ex.: `C:\v\meu-canal`).

---

## 1. O que tem nesta máquina hoje (referência)

| Item | Versão / local | Observação |
|---|---|---|
| Windows + PowerShell | Windows 10/11 | comandos abaixo em PowerShell |
| Git for Windows | 2.53.0.windows.2 · `C:\Program Files\Git\cmd\git.exe` | inclui **Git Bash** em `C:\Program Files\Git\bin\bash.exe` |
| Python 3.12 | 3.12.10 · `%LOCALAPPDATA%\Programs\Python\Python312\python.exe` | **use esta versão**; nesta máquina `python` também aponta para um 3.14 — prefira `py -3.12` |
| ffmpeg / ffprobe | 9.1-full_build (winget Gyan.FFmpeg) | usado no corte, render, loudness |
| yt-dlp | 2026.12.12 | baixar referências/áudio (precisa de Deno) |
| Deno | 2.9.10 | runtime JS do yt-dlp |
| edge-tts | 7.4.2 · `%LOCALAPPDATA%\Python\bin\edge-tts.exe` | TTS neural (vozes pt-BR) |
| OpenCode | app desktop/runtime do usuário | skills registradas em `.opencode/opencode.json` |
| `venv-mapa` | `%USERPROFILE%\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe` | numpy 2.0.2, Pillow 11.3.0, OpenCV 4.10.0.84, shapely 2.2.0, geopandas 1.2.1, matplotlib 3.11.2, mercantile, pyproj, requests |
| `venv-corte`, `venv-motion`, `venv-colagem` | `%USERPROFILE%\.local\share\edit-labs-ai\` | ambientes do plugin Edit Labs AI (faster-whisper, rembg 2.0.69 etc.) |
| Modelo `u2net` | `%USERPROFILE%\.u2net\u2net.onnx` | baixado no 1º uso do recorte (~170 MB) |
| Plugin Edit Labs AI | `.opencode/edit-labs-ai/` (v2.2.0) | vendorizado no repo; 11 subagentes em `.opencode/agents/` |

> **Ubuntu/Linux/macOS:** o método, o kit (`mapa_kit.py`), ffmpeg e edge-tts funcionam; os scripts
> `.ps1` e `.cmd` são específicos de Windows. Nesses sistemas, crie o venv manualmente
> (`python3.12 -m venv ...`, `pip install -r recursos/kit-mapa/requirements.txt`) e rode os
> comandos equivalentes. O plugin original Edit Labs AI tem instruções para Mac/Linux em
> `.opencode/edit-labs-ai/docs/WINDOWS.md` e no README do plugin.

---

## 2. Setup em uma máquina nova — passo a passo

### Passo 0 — clonar o repositório

```powershell
git clone <URL-DO-REPOSITORIO> "meu canal"
Set-Location "meu canal"
[Console]::OutputEncoding = [Text.Encoding]::UTF8   # acentos no console
```

### Passo 1 — programas do sistema

```powershell
winget install Git.Git Python.Python.3.12 Gyan.FFmpeg yt-dlp.yt-dlp DenoLand.Deno
```

- **Python 3.10–3.12** (o kit fixa `numpy 2.0.2`, que não tem pacote para 3.13+). Se `python`
  abrir a Microsoft Store ou apontar para outra versão, use `py -3.12` ou o caminho completo.
- **ffmpeg** inclui o `ffprobe`. **Deno** é exigido pelo yt-dlp no YouTube.
- **edge-tts** (TTS): instale com o Python 3.12 e garanta o diretório de scripts no PATH:
  ```powershell
  & "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" -m pip install --user --upgrade edge-tts
  # se o edge-tts.exe nao for encontrado depois, adicione o diretorio de scripts do usuario ao PATH:
  #   %APPDATA%\Python\Python312\Scripts  (ou %LOCALAPPDATA%\Python\bin, conforme a instalacao)
  edge-tts --version
  edge-tts --list-voices | Select-String "pt-BR"
  ```
- Feche e abra o terminal depois de instalar (o PATH novo só vale em sessões novas). Para
  atualizar o PATH dentro de uma sessão já aberta:
  ```powershell
  $env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')
  ```
- Confira: `py -3.12 --version`, `ffmpeg -version`, `ffprobe -version`, `yt-dlp --version`,
  `deno --version`, `git --version`, `edge-tts --version`.

### Passo 2 — ambiente do kit de mapas (`venv-mapa`, fontes e dados-base)

Na raiz do projeto:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\instalar_kit_mapa.ps1
```

O que o script faz (pode rodar de novo — é idempotente):
1. Encontra o Python 3.12 (`py -3.12` ou o caminho padrão de instalação).
2. Cria `%USERPROFILE%\.local\share\edit-labs-ai\venv-mapa` se não existir.
3. Instala `recursos/kit-mapa/requirements.txt` (numpy, Pillow, OpenCV, requests, mercantile,
   shapely, pyproj, matplotlib, geopandas).
4. Baixa para `recursos/fontes/` as fontes OFL que faltarem (Anton, Bebas Neue, Oswald,
   Montserrat + itálica, Inter) e as licenças `*-OFL.txt`.
5. Roda `recursos/kit-mapa/baixar_dados.py`: baixa `dados/paises_50m.geojson` (Natural Earth 50m,
   ~3,1 MB) e `dados/brasil_ufs.geojson` (API de Malhas do IBGE, 27 UFs, ~278 KB, com `uf` e
   `nome`).

Opções: `-Demo` (já gera o quadro de demonstração), `-ForcarDados` (baixa os dados de novo),
`-RecriarVenv` (apaga e recria o `venv-mapa`).

Teste rápido:

```powershell
$py = "$env:USERPROFILE\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe"
& $py "recursos\kit-mapa\mapa_kit.py" demo
# saída esperada: ok ...\recursos\kit-mapa\exemplos\demo_sulamerica.png
```

- A 1ª execução do `demo` baixa ~322 tiles de satélite (~1,1 MB): ~100 s nesta máquina. Com o
  cache em `recursos/kit-mapa/dados/tiles_cache/` (não vai para o git) cai para ~9 s.
- Dados e demo já estão versionados no repo (`dados/*.geojson`, `exemplos/demo_sulamerica.png`);
  o script só baixa o que faltar.

### Passo 3 — plugin Edit Labs AI e seus ambientes (`venv-corte`, `venv-motion`, `venv-colagem`)

O plugin já está **vendorizado** em `.opencode/edit-labs-ai/` e os 11 subagentes em
`.opencode/agents/edit-labs-ai-*.md`. O `.opencode/opencode.json` registra as skills:

```json
{ "$schema": "https://opencode.ai/config.json", "skills": [ "./.opencode/edit-labs-ai/skills" ] }
```

Para criar os ambientes Python do plugin nesta máquina (uma vez):

```powershell
& ".opencode/edit-labs-ai/bin/editlabs-setup.cmd" --colagem --recorte
& ".opencode/edit-labs-ai/bin/editlabs-verificar.cmd"
```

- `--colagem` cria o ambiente do motor de colagem (`venv-colagem`, `venv-motion`); `--recorte`
  instala o `rembg` (`rembg==2.0.69`) para recortar fotos localmente no Windows. O modelo
  `u2net.onnx` (~170 MB) baixa sozinho no primeiro recorte em `%USERPROFILE%\.u2net\`.
- A saída final esperada do verificador é **"Edit Labs AI: tudo pronto."**
- Os `.cmd` em `.opencode/edit-labs-ai/bin/` são atalhos Windows que chamam o **Git Bash**
  (`%ProgramFiles%\Git\bin\bash.exe`) e executam os lançadores bash do plugin (`clpy`, `cvpy`,
  `editlabs-setup`, …). Eles funcionam chamados pelo caminho completo, mesmo sem PATH:
  ```powershell
  & ".opencode/edit-labs-ai/bin/clpy.cmd" ".opencode/edit-labs-ai/skills/colagem-camadas/exemplos/teste_rapido.py"
  ```
- (Opcional) adicionar a pasta `bin` ao PATH do usuário para chamar os comandos pelo nome:
  ```powershell
  $bin = (Resolve-Path ".opencode\edit-labs-ai\bin").Path
  $p = [Environment]::GetEnvironmentVariable('Path','User')
  if ($p -notlike "*$bin*") { [Environment]::SetEnvironmentVariable('Path', "$p;$bin", 'User') }
  ```
  Se o repositório for movido de pasta, refaça isso com o novo caminho. Reinicie o OpenCode/terminal
  depois. (Neste projeto, chamar sempre pelo caminho completo é o jeito mais seguro.)
- Comandos disponíveis: `editlabs-setup`, `editlabs-verificar`, `editlabs-baixar`,
  `editlabs-assets`, `vch`, `cvpy`, `cv-*`, `mvpy`, `mv-novo-projeto`, `clpy`, `di`.
- **Pacotes grandes opcionais** (só se for usar colagem/3D): `& ".opencode/edit-labs-ai/bin/editlabs-assets.cmd"`
  lista os pacotes; `editlabs-baixar` baixa os aprovados. O **Blender** é opcional (não instalado
  nesta máquina) e só serve para modelos 3D próprios. **Não** são necessários para os vídeos-mapa.
- **O que foi adaptado nesta cópia vendorizada** (em relação ao plugin original `paullabs/edit-labs-ai`):
  1. caminhos absolutos nos `.md` do plugin e dos subagentes viraram relativos
     (`.opencode/edit-labs-ai/...`);
  2. foram criados os 11 subagentes em `.opencode/agents/` com os IDs `edit-labs-ai:*`;
  3. os `.cmd` de `bin/` chamam o Git Bash (`clpy.cmd`, `editlabs-setup.cmd`, …);
  4. `skills/corte-viral/verificar.py` recebeu um ajuste para não acusar falsamente falta do
     ambiente `motion-vox`;
  5. `.gitattributes` (raiz e `bin/.gitattributes`) preserva os lançadores bash com **LF** e os
     `.cmd` com **CRLF**.
- Alternativa oficial (outra máquina/Claude Code): instalar o plugin pelo marketplace
  `/plugin marketplace add paullabs/edit-labs-ai` → `/plugin install edit-labs-ai@edit-labs-ai`
  (o README do plugin está em `.opencode/edit-labs-ai/README.md`). Aqui não é necessário: a cópia
  local é que vale.

### Passo 4 — verificar tudo

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\verificar_ambiente.ps1
```

O script confere: ferramentas do sistema (Python 3.12, ffmpeg, ffprobe, yt-dlp, deno, git, Git
Bash), plugin/opencode.json/subagentes, os 4 venvs e imports-chave, modelo u2net, fontes, dados
do kit, demo, conectividade (EOX e Esri), presença das referências e pastas do projeto. Termina
com `Resumo: 0 falha(s), N aviso(s).` e código de saída 0. Avisos comuns e aceitáveis: modelo do
rembg ainda não baixado; rede momentaneamente sem resposta; algum opcional ausente.

> **Observação:** o script usa `py -3.12` e caminhos relativos à raiz; rode-o a partir da raiz do
> projeto. Nesta máquina ele foi testado e passou.

### Passo 5 — TTS (`edge-tts`)

Vozes pt disponíveis (listadas pelo `edge-tts --list-voices`): `pt-BR-AntonioNeural` (voz oficial),
`pt-BR-FranciscaNeural`, `pt-PT-DuarteNeural`, `pt-PT-RaquelNeural`.

```powershell
edge-tts --voice pt-BR-AntonioNeural `
  --file "narracoes\meu-texto.txt" `
  --write-media "narracoes\meu-audio.mp3" `
  --write-subtitles "narracoes\meu-audio.vtt"
```

- O `.vtt` sai com tempos no formato SRT (`00:00:00,100 --> ...`), uma frase por bloco; use-o
  para a grade de batidas e para as legendas.
- As narrações do rascunho Bir Tawil foram geradas assim (vozes e durações):
  `bir-tawil-ptbr-antonio.mp3` (38,208 s), `bir-tawil-ptbr-francisca.mp3` (33,312 s),
  `bir-tawil-pt-pt-duarte.mp3` (33,456 s); texto em `narracoes/bir-tawil-texto.txt`.
- Requer internet. Veja em `docs/02-METODO-VIDEO-MAPA.md` §4 a ressalva de licença do TTS para
  canais monetizados.

### Passo 6 — opcional (só se for usar transcrição do plugin)

`faster-whisper` já vem nos venvs do plugin; o modelo do Whisper **não** é baixado de antemão
(~1,6 GB no primeiro uso). Nada disso é necessário para o kit de mapas. O **yt-dlp** baixa
referências ou áudio quando autorizado (requer Deno). Respeite direitos autorais: use só para
estudo/análise, como nas referências deste projeto.

---

## 3. O que fica fora do repositório (e é recriável)

| Fora do repo | Onde | Como recriar |
|---|---|---|
| `venv-mapa` | `%USERPROFILE%\.local\share\edit-labs-ai\venv-mapa` | `scripts\instalar_kit_mapa.ps1` |
| `venv-corte`, `venv-motion`, `venv-colagem` | `%USERPROFILE%\.local\share\edit-labs-ai\` | `editlabs-setup.cmd --colagem --recorte` |
| Modelo u2net | `%USERPROFILE%\.u2net\u2net.onnx` | baixa no 1º recorte (`clpy recorte.py`) |
| `edge-tts` | Python 3.12 do usuário | `pip install --user edge-tts` |
| Programas | Python 3.12, ffmpeg, yt-dlp, deno, git, Git Bash | `winget install ...` (§2) |
| Cache de tiles | `recursos/kit-mapa/dados/tiles_cache/` | baixado sob demanda pelo `mapa_kit.py` |
| `__pycache__/` | vários | não versionado; recriado ao rodar |
| `referencias/_intermediarios/` | dentro do repo, **ignorado pelo git** | dup. temporária dos downloads; não faz falta (os finais estão em `referencias/01..04`) |
| PATH do usuário | aponta para `.opencode/edit-labs-ai/bin` | opcional; veja §2 passo 3 |

O repositório versionado contém: código, dados-base (`dados/*.geojson`), fontes OFL, demo,
referências (vídeos/quadros/transcrições), documentos, scripts, plugin e rascunhos.

---

## 4. Comandos do dia a dia

```powershell
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$env:PYTHONUTF8 = '1'
$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')
$py = "$env:USERPROFILE\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe"

# verificar ambiente
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\verificar_ambiente.ps1

# kit de mapas
& $py "recursos\kit-mapa\mapa_kit.py" demo
& $py "recursos\kit-mapa\baixar_dados.py" --forcar

# refazer quadros/transcrições das 4 referências de geografia (sobrescreve frames/sheets/transcricoes)
& $py "referencias\youtube\outro-mapa\_analise\extrair_quadros.py"

# plugin
& ".opencode/edit-labs-ai/bin/editlabs-verificar.cmd"
& ".opencode/edit-labs-ai/bin/clpy.cmd" --help   # (ou o comando desejado)

# render de um projeto (exemplo)
& $py "projetos\<slug>\render.py"

# medir loudness de um master
ffmpeg -hide_banner -i "projetos\<slug>\entrega\<slug>.mp4" -af ebur128=peak=true -f null -
```

---

## 5. Problemas comuns

| Sintoma | Causa | Solução |
|---|---|---|
| `python --version` mostra 3.13/3.14 e o pip falha no numpy 2.0.2 | versão errada no PATH | use `py -3.12` / `...Python312\python.exe`; os scripts já priorizam o 3.12 |
| `pip` tenta compilar algo / erro no numpy | Python 3.13+ ou 32 bits | instale Python 3.12 64 bits; `editlabs-setup --refazer` ou `instalar_kit_mapa.ps1 -RecriarVenv` |
| `'bash' não é reconhecido` ao chamar `.cmd` | Git Bash ausente | `winget install Git.Git`; confira `C:\Program Files\Git\bin\bash.exe` |
| `bash\r: No such file or directory` | fim de linha CRLF em lançador bash | o repo tem `.gitattributes` (LF em `bin/`); se persistir: `git config --global core.autocrlf input` e clone de novo |
| `.cmd` não acha o script / plugin não roda | projeto movido ou PATH antigo | chame pelo caminho completo entre aspas; reabra o terminal/sessão |
| `editlabs-setup` diz que o ambiente não foi preparado | venvs ausentes (máquina nova) | rode `editlabs-setup.cmd --colagem --recorte` |
| `clpy recorte.py` reclama de `rembg`/modelo | `--recorte` não rodou ou modelo ausente | rode `editlabs-setup.cmd --recorte`; na 1ª vez baixa o u2net (~170 MB) |
| Acentos quebrados no console/arquivo | codificação do Windows | `[Console]::OutputEncoding = [Text.Encoding]::UTF8`; `$env:PYTHONUTF8='1'` |
| Quadro some ao salvar | `cv2.imwrite` com caminho acentuado | use PIL (`mapa_kit.salvar`) |
| OpenCode não lista as skills | `opencode.json` não carregado ou sessão antiga | confira `.opencode/opencode.json`; reabra a sessão a partir da raiz do projeto |
| `edge-tts` não encontrado | script do usuário fora do PATH | chame o `edge-tts.exe` pelo caminho (`%LOCALAPPDATA%\Python\bin\edge-tts.exe`) ou adicione ao PATH |
| Tiles EOX/Esri falham | rede/proxy/instabilidade | o kit tenta 3×; rode de novo; verifique `https://tiles.maps.eox.at` e `server.arcgisonline.com` |
| Caminhos muito longos / OneDrive travando render | pasta profunda + acento + sync | copie para `C:\v\meu-canal`; pause o sync do OneDrive durante renders grandes |
| Antivírus bloqueia ffmpeg/deno | falso positivo | adicione `%USERPROFILE%\.local\share\edit-labs-ai` e os bins do ffmpeg/deno às exceções |
| `ffmpeg` não acha `ass=`/`libass` | build sem libass | use o ffmpeg do winget (Gyan.FFmpeg full) ou compile com `--enable-libass` |
| Modelo do Whisper demora | download de ~1,6 GB no 1º uso | normal; só afeta transcrição, não o kit |

---

## 6. Segurança, segredos e o que não versionar

- **Nenhum segredo é necessário** para o kit de mapas ou para o método (sem chaves de API). Não
  commite `.env`, tokens, cookies do YouTube (`cookies.txt`), arquivos pessoais do `baixados/`
  fora dos que já estão registrados, nem caches.
- O `.gitignore` da raiz já ignora `__pycache__/`, `*.pyc`, `recursos/kit-mapa/dados/tiles_cache/`,
  `referencias/_intermediarios/`, `.env*`, `cookies.txt`, `*.log`, `.DS_Store`, `Thumbs.db`.
- Tamanho do repositório: ~0,5 GB com as mídias de referência. Nenhum arquivo passa de 100 MB
  (o maior é `referencias/02 - ... Transnistria ...mp4`, 60,7 MB), então o push no GitHub funciona
  sem Git LFS; veja no `README.md` as opções para deixar o repo mais leve.
