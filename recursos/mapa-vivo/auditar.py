# -*- coding: utf-8 -*-
"""CLI do Mapa Vivo — audita plano visual (JSON) ou vídeo pronto (MP4).

Exemplos:
    <venv-mapa>/python recursos/mapa-vivo/auditar.py plano projetos/zerao/plano_visual.json --gate
    <venv-mapa>/python recursos/mapa-vivo/auditar.py video projetos/zerao/entrega/zerao.mp4 --folha saida/folha.jpg --json saida/auditoria.json --gate

Código de saída: 0 = aprovado (ou sem --gate); 1 = reprovado com --gate; 2 = erro de uso/arquivo.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
if str(AQUI) not in sys.path:
    sys.path.insert(0, str(AQUI))

from mapa_vivo import auditar_plano, auditar_video  # noqa: E402


def _markdown(rel) -> str:
    estado = "APROVADO" if rel.aprovado else "REPROVADO"
    linhas = [
        f"# Auditoria Mapa Vivo — {rel.titulo}", "",
        f"- **Tipo:** {rel.tipo}", f"- **Duração:** {rel.duracao:.2f} s",
        f"- **Resultado:** {estado} ({len(rel.erros)} erro(s), {len(rel.alertas)} alerta(s))", "",
        "## Métricas", "",
    ]
    for k, v in rel.metricas.items():
        if isinstance(v, (dict, list)):
            continue
        linhas.append(f"- `{k}`: {v}")
    for titulo, itens in (("Erros", rel.erros), ("Alertas", rel.alertas), ("Info", rel.infos)):
        if not itens:
            continue
        linhas += ["", f"## {titulo}", ""]
        for a in itens:
            quando = ""
            if a.inicio is not None:
                quando = (f" ({a.inicio:.2f}–{a.fim:.2f} s)" if a.fim is not None and abs(a.fim - a.inicio) > 0.01
                          else f" (t={a.inicio:.2f} s)")
            dica = f" — *Dica:* {a.dica}" if a.dica else ""
            linhas.append(f"- **{a.codigo}**{quando}: {a.mensagem}{dica}")
    if rel.metricas.get("trechos_detalhe"):
        linhas += ["", "## Trechos de fundo contínuo", "",
                   "| # | início (s) | fim (s) | duração (s) | grupo de fundo repetido |",
                   "|---|---|---|---|---|"]
        for i, tr in enumerate(rel.metricas["trechos_detalhe"]):
            linhas.append(f"| {i} | {tr['ini']:.2f} | {tr['fim']:.2f} | {tr['dur']:.2f} | "
                          f"{tr['grupo'] or '—'} |")
    return "\n".join(linhas) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Mapa Vivo — auditor de repetição de mapas e ganchos")
    sub = ap.add_subparsers(dest="cmd", required=True)

    pp = sub.add_parser("plano", help="audita um plano visual (JSON)")
    pp.add_argument("arquivo")
    pp.add_argument("--json", dest="json_saida", default=None, help="salva o relatório em JSON")
    pp.add_argument("--md", dest="md_saida", default=None, help="salva o relatório em Markdown")
    pp.add_argument("--gate", action="store_true", help="código de saída 1 se reprovar")
    pp.add_argument("--completo", action="store_true", help="mostra também INFO")

    pv = sub.add_parser("video", help="audita um vídeo pronto (MP4)")
    pv.add_argument("arquivo")
    pv.add_argument("--json", dest="json_saida", default=None, help="salva o relatório em JSON")
    pv.add_argument("--md", dest="md_saida", default=None, help="salva o relatório em Markdown")
    pv.add_argument("--folha", default=None, help="salva folha de contato dos trechos representativos")
    pv.add_argument("--gate", action="store_true", help="código de saída 1 se reprovar")
    pv.add_argument("--max-continuo", type=float, default=5.0, help="limite duro de fundo contínuo (s)")
    pv.add_argument("--meta-continuo", type=float, default=4.5, help="meta de fundo contínuo (s)")
    pv.add_argument("--limiar-corte", type=float, default=None,
                    help="diferença mínima para contar troca de fundo (padrão: automático)")
    pv.add_argument("--fps", type=float, default=10.0, help="amostras por segundo da análise (padrão 10)")
    pv.add_argument("--completo", action="store_true", help="mostra também INFO")

    args = ap.parse_args(argv)
    try:
        if args.cmd == "plano":
            rel = auditar_plano(args.arquivo)
        else:
            rel = auditar_video(args.arquivo, fps_amostra=args.fps, max_continuo=args.max_continuo,
                                meta_continuo=args.meta_continuo, limiar_corte=args.limiar_corte,
                                folha=args.folha)
    except Exception as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2

    print(rel.texto(detalhado=True))
    if args.json_saida:
        rel.salvar_json(args.json_saida)
        print(f"json: {args.json_saida}")
    if args.md_saida:
        p = Path(args.md_saida)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(_markdown(rel), encoding="utf-8")
        print(f"md: {p}")
    if args.gate and not rel.aprovado:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
