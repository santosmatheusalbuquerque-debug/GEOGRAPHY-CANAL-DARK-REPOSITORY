from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

_RX = re.compile(r"(\d{2}:\d{2}:\d{2})[,.](\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2})[,.](\d{3})")
_TAGS = re.compile(r"<[^>]+>")
_WORDS = re.compile(r"[^\W_]+(?:['’][^\W_]+)*|\d+(?:[.,]\d+)*", re.UNICODE)


def _seconds(hms: str, millis: str) -> float:
    h, m, s = (int(x) for x in hms.split(":"))
    return h * 3600 + m * 60 + s + int(millis) / 1000.0


def parse_vtt(path: Path) -> list[dict]:
    """Lê WebVTT/SRT com cues de frase ou palavra e produz tokens estáveis w00001…."""
    raw = path.read_text(encoding="utf-8-sig")
    lines = raw.replace("\r\n", "\n").replace("\r", "\n").splitlines()
    cues: list[dict] = []
    i = 0
    while i < len(lines):
        m = _RX.search(lines[i])
        if not m:
            i += 1
            continue
        start = _seconds(m.group(1), m.group(2))
        end = _seconds(m.group(3), m.group(4))
        i += 1
        body = []
        while i < len(lines) and lines[i].strip():
            body.append(lines[i].strip())
            i += 1
        text = _TAGS.sub("", " ".join(body)).replace("&nbsp;", " ").replace("&amp;", "&")
        words = [x.group(0) for x in _WORDS.finditer(text)]
        if end <= start or not words:
            continue
        cues.append({"start": start, "end": end, "words": words})
    if not cues:
        raise ValueError(f"Nenhum cue com timestamp/texto reconhecido em {path}")
    out: list[dict] = []
    for cue in cues:
        # VTT de frase não oferece tempo interno por palavra; estimamos distribuição linear
        # e marcamos estimate=true. Cues de palavra são mantidos sem estimativa.
        duration = cue["end"] - cue["start"]
        n = len(cue["words"])
        for j, word in enumerate(cue["words"]):
            out.append({
                "id": f"w{len(out)+1:05d}",
                "texto": word,
                "inicio": cue["start"] + duration * j / n,
                "fim": cue["start"] + duration * (j+1) / n,
                "estimate": n > 1,
            })
    return out


def _vtt_to_srt(path: Path) -> Path:
    """SRT não precisa de conversão de bytes; apenas valida parsing compartilhado."""
    return path


def main() -> int:
    ap = argparse.ArgumentParser(description="Cria manifesto de palavras com IDs para ancoragem de storyboard/revisão.")
    ap.add_argument("subtitle", type=Path, help="VTT ou SRT da narração")
    ap.add_argument("--output", type=Path, help="JSON de saída; padrão: <subtitle>.palavras.json")
    ap.add_argument("--slug", help="slug para metadados")
    args = ap.parse_args()
    words = parse_vtt(args.subtitle)
    out = args.output or args.subtitle.with_suffix(".palavras.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "schema_version": 1,
        "source": str(args.subtitle),
        "slug": args.slug,
        "timing_note": "Cues com várias palavras têm tempos estimados por distribuição linear; prefira VTT word-level quando disponível.",
        "palavras": words,
    }
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(words)} palavras com IDs; {sum(w['estimate'] for w in words)} com tempo estimado.")
    print(f"Manifesto salvo em {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
