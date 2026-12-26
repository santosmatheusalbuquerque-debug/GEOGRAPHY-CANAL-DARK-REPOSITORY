# -*- coding: utf-8 -*-
"""Mapa Vivo — regras de anti-repetição de mapas e ganchos múltiplos.

Este módulo é o GATE. Ele não desenha nada: lê um plano visual (JSON) e reprova
qualquer linha do tempo que:

  * deixe o mesmo mapa/base/canvas mais de 5,0 s contínuos na tela (meta 4,5 s);
  * repita a mesma combinação (base, forma, paleta) ou use a mesma base mais de
    2 vezes (3 só como callback no terço final, marcado `callback: true`);
  * troque de beat mudando menos de 2 eixos entre base, linguagem, forma e paleta;
  * use poucas linguagens cartográficas, uma linguagem dominante (>50%) ou três
    beats seguidos da mesma linguagem;
  * tenha beat sem interação/dinâmica, ou não use (em vídeo >=18 s) contorno
    dinâmico, mapa deslizante/slider e destaque de região;
  * tenha o primeiro gancho depois de 0,2 s, lacuna entre ganchos > 3,2 s,
    menos de 3 ganchos por 10 s, menos de 5 tipos de gancho, três ganchos do mesmo tipo seguidos,
    CTA ausente ou payoff que não paga a promessa.

Uso:
    from mapa_vivo import Plano, exigir_plano, auditar_plano
    plano = Plano.de_json("projetos/<slug>/plano_visual.json")
    rel = exigir_plano(plano)          # levanta MapaRejeitadoError se reprovar
    # ou, dentro do render:
    exigir_plano("projetos/<slug>/plano_visual.json", sys_exit=True)
"""
from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

# ----------------------------------------------------------------------------- vocabulário
GRUPO_CONTORNO = frozenset({
    "contorno_animado", "rota", "radar", "anel", "ripple", "setas_fluxo",
    "varredura", "morph",
})
GRUPO_DESLIZANTE = frozenset({
    "slider", "comparacao", "lupa", "camada_alternavel", "abas", "toggle",
    "mapa_deslizante", "deslizar_painel",
})
GRUPO_DESTAQUE = frozenset({
    "destaque_regiao", "coropleta", "spotlight", "foco",
})
GRUPOS = {
    "contorno": GRUPO_CONTORNO,
    "deslizante": GRUPO_DESLIZANTE,
    "destaque": GRUPO_DESTAQUE,
}
GRUPO_ROTULO = {
    "contorno": "contorno dinâmico (contorno_animado, rota, radar, anel, ripple, setas_fluxo, varredura, morph)",
    "deslizante": "mapa deslizante/interativo (slider, comparacao, mapa_deslizante, deslizar_painel, lupa, camada_alternavel, abas, toggle)",
    "destaque": "destaque de região (destaque_regiao, coropleta, spotlight, foco)",
}
INTERACOES_EXTRAS = frozenset({
    "mascara_forma", "transicao_mascara", "troca_paleta", "tooltip", "carimbo",
    "texto_escala", "contador", "zoom_punch", "botao_ab", "globo_girando",
    "pan", "cartao_foto",
})
INTERACOES_VALIDAS = frozenset().union(*GRUPOS.values(), INTERACOES_EXTRAS)

TIPOS_GANCHO = frozenset({
    "pergunta", "anomalia_visual", "contraste", "numero", "promessa", "revelacao",
    "virada", "pattern_interrupt", "comparacao", "payoff", "cta", "callback",
})
TIPOS_ABERTURA = frozenset({"pergunta", "anomalia_visual", "contraste", "numero", "promessa"})

_EPS = 1e-6


def _f(valor: Any, padrao: float = 0.0) -> float:
    try:
        return float(valor)
    except (TypeError, ValueError):
        return padrao


# ----------------------------------------------------------------------------- modelo
@dataclass
class Beat:
    """Um trecho contínuo com um canvas/base de mapa e um look próprios."""
    id: str
    t0: float
    t1: float
    base: str
    linguagem: str
    forma: str
    paleta: str
    interacoes: list[str] = field(default_factory=list)
    callback: bool = False
    nota: str = ""

    @property
    def duracao(self) -> float:
        return max(0.0, self.t1 - self.t0)

    def para_dict(self) -> dict:
        return {
            "id": self.id, "t0": self.t0, "t1": self.t1, "base": self.base,
            "linguagem": self.linguagem, "forma": self.forma, "paleta": self.paleta,
            "interacoes": list(self.interacoes), "callback": bool(self.callback),
            "nota": self.nota,
        }

    @classmethod
    def de_dict(cls, d: dict, indice: int = 0) -> "Beat":
        inter = d.get("interacoes") or []
        if isinstance(inter, str):
            inter = [x.strip() for x in inter.split(",") if x.strip()]
        return cls(
            id=str(d.get("id") or f"b{indice + 1}"),
            t0=_f(d.get("t0")), t1=_f(d.get("t1")),
            base=str(d.get("base") or "?"),
            linguagem=str(d.get("linguagem") or "?"),
            forma=str(d.get("forma") or "?"),
            paleta=str(d.get("paleta") or "?"),
            interacoes=[str(x) for x in inter],
            callback=bool(d.get("callback", False)),
            nota=str(d.get("nota") or ""),
        )


@dataclass
class Gancho:
    t: float
    tipo: str
    texto: str = ""

    def para_dict(self) -> dict:
        return {"t": self.t, "tipo": self.tipo, "texto": self.texto}

    @classmethod
    def de_dict(cls, d: dict) -> "Gancho":
        return cls(t=_f(d.get("t")), tipo=str(d.get("tipo") or "?"), texto=str(d.get("texto") or ""))


@dataclass
class Payoff:
    t: float
    texto: str = ""

    def para_dict(self) -> dict:
        return {"t": self.t, "texto": self.texto}

    @classmethod
    def de_dict(cls, d: Any) -> "Payoff | None":
        if d is None:
            return None
        if isinstance(d, (int, float)):
            return cls(t=float(d), texto="")
        return cls(t=_f(d.get("t")), texto=str(d.get("texto") or ""))


@dataclass
class Plano:
    titulo: str = ""
    duracao: float = 0.0
    beats: list[Beat] = field(default_factory=list)
    ganchos: list[Gancho] = field(default_factory=list)
    promessa: str = ""
    payoff: Payoff | None = None
    meta: dict = field(default_factory=dict)

    def para_dict(self) -> dict:
        return {
            "titulo": self.titulo, "duracao": self.duracao,
            "promessa": self.promessa,
            "payoff": self.payoff.para_dict() if self.payoff else None,
            "beats": [b.para_dict() for b in self.beats],
            "ganchos": [g.para_dict() for g in self.ganchos],
            "meta": self.meta,
        }

    def salvar(self, caminho: str | Path, indent: int = 2) -> Path:
        caminho = Path(caminho)
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(json.dumps(self.para_dict(), ensure_ascii=False, indent=indent) + "\n",
                           encoding="utf-8")
        return caminho

    @classmethod
    def de_dict(cls, d: dict) -> "Plano":
        beats = [Beat.de_dict(x, i) for i, x in enumerate(d.get("beats") or [])]
        ganchos = [Gancho.de_dict(x) for x in (d.get("ganchos") or [])]
        dur = d.get("duracao")
        if dur is None:
            dur = max([b.t1 for b in beats] + [g.t for g in ganchos] + [0.0])
        return cls(
            titulo=str(d.get("titulo") or ""), duracao=_f(dur), beats=beats, ganchos=ganchos,
            promessa=str(d.get("promessa") or ""), payoff=Payoff.de_dict(d.get("payoff")),
            meta=dict(d.get("meta") or {}),
        )

    @classmethod
    def de_json(cls, caminho: str | Path) -> "Plano":
        with open(caminho, encoding="utf-8") as f:
            return cls.de_dict(json.load(f))

    def ordenado(self) -> "Plano":
        return Plano(
            titulo=self.titulo, duracao=self.duracao,
            beats=sorted(self.beats, key=lambda b: b.t0),
            ganchos=sorted(self.ganchos, key=lambda g: g.t),
            promessa=self.promessa, payoff=self.payoff, meta=dict(self.meta),
        )

    def beat_em(self, t: float) -> Beat | None:
        """Beat ativo em t (para uso no render: interações/estilo do trecho)."""
        for b in self.beats:
            if b.t0 - _EPS <= t < b.t1 - _EPS or (abs(t - self.duracao) < 0.05 and abs(t - b.t1) < 0.05):
                return b
        return None

    def auditar(self, regras: "Regras | None" = None) -> "Relatorio":
        return auditar_plano(self, regras)


# ----------------------------------------------------------------------------- parâmetros
@dataclass
class Regras:
    # mapa/base na tela
    max_continuo: float = 5.0            # REGRA DURA: nunca mais de 5 s no mesmo mapa/base
    meta_continuo: float = 4.5           # meta de excelência (acima disso vira alerta)
    max_aparicoes_base: int = 2          # vezes que uma base pode voltar no vídeo
    max_aparicoes_callback: int = 3      # 3ª aparição só como callback no terço final
    callback_apos_frac: float = 0.60
    max_trecho_linguagem: float = 8.0    # mesma linguagem contínua (soma de beats)
    max_mesma_linguagem_seguida: int = 2
    max_share_linguagem: float = 0.50
    min_mudancas_adjacente: int = 2      # eixos que precisam mudar entre beats vizinhos
    # interações
    min_tipos_interacao: int = 4
    min_duracao_grupos: float = 18.0
    # ganchos
    primeiro_gancho: float = 0.20        # REGRA DURA
    meta_primeiro_gancho: float = 0.15
    intervalo_gancho: float = 3.2        # REGRA DURA: nenhum intervalo > 3,2 s
    meta_intervalo_gancho: float = 2.8
    min_ganchos_10s: float = 3.0         # densidade mínima de eventos de gancho
    min_tipos_gancho: int = 5
    max_tipo_seguido: int = 2
    cta_apos_frac: float = 0.75
    payoff_min_frac: float = 0.55
    payoff_max_frac: float = 0.97
    payoff_tolerancia: float = 1.0


# ----------------------------------------------------------------------------- relatório
@dataclass
class Achado:
    codigo: str
    gravidade: str          # ERRO | ALERTA | INFO
    mensagem: str
    inicio: float | None = None
    fim: float | None = None
    dica: str = ""

    def para_dict(self) -> dict:
        return {"codigo": self.codigo, "gravidade": self.gravidade, "mensagem": self.mensagem,
                "inicio": self.inicio, "fim": self.fim, "dica": self.dica}

    def linha(self) -> str:
        quando = ""
        if self.inicio is not None:
            if self.fim is not None and abs(self.fim - self.inicio) > 0.01:
                quando = f" [{self.inicio:.2f}-{self.fim:.2f} s]"
            else:
                quando = f" [t={self.inicio:.2f} s]"
        txt = f"[{self.gravidade}] {self.codigo}{quando}: {self.mensagem}"
        if self.dica:
            txt += f" -> {self.dica}"
        return txt


@dataclass
class Relatorio:
    tipo: str
    titulo: str
    aprovado: bool
    duracao: float
    erros: list[Achado] = field(default_factory=list)
    alertas: list[Achado] = field(default_factory=list)
    infos: list[Achado] = field(default_factory=list)
    metricas: dict = field(default_factory=dict)

    @property
    def achados(self) -> list[Achado]:
        return self.erros + self.alertas + self.infos

    def para_dict(self) -> dict:
        return {
            "tipo": self.tipo, "titulo": self.titulo, "aprovado": self.aprovado,
            "duracao": self.duracao, "erros": [a.para_dict() for a in self.erros],
            "alertas": [a.para_dict() for a in self.alertas],
            "infos": [a.para_dict() for a in self.infos], "metricas": self.metricas,
        }

    def salvar_json(self, caminho: str | Path) -> Path:
        caminho = Path(caminho)
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(json.dumps(self.para_dict(), ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")
        return caminho

    def linha_resumo(self) -> str:
        estado = "APROVADO" if self.aprovado else "REPROVADO"
        return (f"Mapa Vivo [{self.tipo}] {estado}: {self.titulo or '(sem título)'} — "
                f"{len(self.erros)} erro(s), {len(self.alertas)} alerta(s)")

    def texto(self, detalhado: bool = True) -> str:
        linhas = [
            "=== MAPA VIVO · AUDITORIA ===",
            f"Título: {self.titulo or '(sem título)'}",
            f"Tipo: {self.tipo} | Duração: {self.duracao:.2f} s | Resultado: "
            + ("APROVADO" if self.aprovado else "REPROVADO"),
            f"Erros: {len(self.erros)} | Alertas: {len(self.alertas)}",
        ]
        if self.metricas:
            linhas.append("Métricas: " + " | ".join(f"{k}={v}" for k, v in self.metricas.items()))
        if detalhado:
            for titulo, itens in (("ERROS (bloqueiam o render)", self.erros),
                                  ("ALERTAS (não bloqueiam, mas corrija)", self.alertas),
                                  ("INFO", self.infos)):
                if itens:
                    linhas.append(f"\n{titulo}:")
                    linhas.extend("  " + a.linha() for a in itens)
        return "\n".join(linhas)


class MapaRejeitadoError(RuntimeError):
    """Levantado por exigir_plano quando o plano visual fere alguma regra dura."""

    def __init__(self, mensagem: str, relatorio: Relatorio):
        super().__init__(mensagem)
        self.relatorio = relatorio


# ----------------------------------------------------------------------------- auditoria do plano
def _media(v: list[float]) -> float:
    return sum(v) / len(v) if v else 0.0


def auditar_plano(plano: Plano | dict | str | Path, regras: Regras | None = None) -> Relatorio:
    """Confere o plano visual e devolve um Relatorio (não levanta exceção)."""
    if isinstance(plano, (str, Path)):
        plano = Plano.de_json(plano)
    elif isinstance(plano, dict):
        plano = Plano.de_dict(plano)
    r = regras or Regras()
    p = plano.ordenado()
    D = p.duracao
    erros: list[Achado] = []
    alertas: list[Achado] = []
    infos: list[Achado] = []

    def err(cod: str, msg: str, ini: float | None = None, fim: float | None = None, dica: str = ""):
        erros.append(Achado(cod, "ERRO", msg, ini, fim, dica))

    def ale(cod: str, msg: str, ini: float | None = None, fim: float | None = None, dica: str = ""):
        alertas.append(Achado(cod, "ALERTA", msg, ini, fim, dica))

    def inf(cod: str, msg: str, ini: float | None = None, fim: float | None = None):
        infos.append(Achado(cod, "INFO", msg, ini, fim))

    beats = p.beats
    ganchos = p.ganchos
    metricas: dict[str, Any] = {"duracao_s": round(D, 2), "beats": len(beats), "ganchos": len(ganchos)}

    if D <= 0 or not beats:
        err("E_ESTRUTURA", "plano sem duração ou sem beats.", dica="defina duracao e a lista de beats.")
        return Relatorio("plano", p.titulo, False, max(D, 0.0), erros, alertas, infos, metricas)

    # ---- 1. estrutura e cobertura
    for i, b in enumerate(beats):
        if b.t1 <= b.t0 + _EPS:
            err("E_ESTRUTURA", f"beat {b.id}: t1 ({b.t1:.2f}) <= t0 ({b.t0:.2f}).", b.t0, b.t1)
        for campo in ("base", "linguagem", "forma", "paleta"):
            if not getattr(b, campo) or getattr(b, campo) == "?":
                err("E_ESTRUTURA", f"beat {b.id}: campo '{campo}' vazio.", b.t0, b.t1)
    if beats and abs(beats[0].t0) > 0.05:
        err("E_ESTRUTURA", f"o plano começa em {beats[0].t0:.2f} s, não em 0.", 0.0, beats[0].t0,
            "comece o 1º beat em 0.0.")
    for a, b in zip(beats, beats[1:]):
        if b.t0 > a.t1 + 0.03:
            err("E_ESTRUTURA", f"buraco de {b.t0 - a.t1:.2f} s entre {a.id} e {b.id} "
                f"({a.t1:.2f} -> {b.t0:.2f}).", a.t1, b.t0, "cubra a linha do tempo sem intervalos.")
        elif b.t0 < a.t1 - 0.03:
            err("E_ESTRUTURA", f"sobreposição de {a.t1 - b.t0:.2f} s entre {a.id} e {b.id}.", b.t0, a.t1)
    if beats and abs(beats[-1].t1 - D) > 0.05:
        err("E_ESTRUTURA", f"o último beat termina em {beats[-1].t1:.2f} s, mas a duração é {D:.2f} s.",
            beats[-1].t1, D)
    metricas["cobertura_s"] = round(sum(b.duracao for b in beats), 2)

    # ---- 2. mapa/base contínuo (REGRA DOS 5 SEGUNDOS) e aparições
    blocos: list[dict] = []
    for b in beats:
        if blocos and blocos[-1]["base"] == b.base:
            bl = blocos[-1]
            bl["fim"] = b.t1
            bl["ids"].append(b.id)
            bl["callback"] = bl["callback"] or b.callback
        else:
            blocos.append({"base": b.base, "ini": b.t0, "fim": b.t1, "ids": [b.id],
                           "callback": b.callback})
    for bl in blocos:
        bl["dur"] = bl["fim"] - bl["ini"]
        if bl["dur"] > r.max_continuo + _EPS:
            err("E_MAPA_LONGO",
                f"mapa/base '{bl['base']}' fica {bl['dur']:.2f} s contínuos na tela (limite duro {r.max_continuo:.1f} s; "
                f"beats {', '.join(bl['ids'])}).", bl["ini"], bl["fim"],
                f"troque de base ou de mapa até {r.meta_continuo:.1f} s; não emende beats do mesmo canvas.")
        elif bl["dur"] > r.meta_continuo + _EPS:
            ale("A_MAPA_LONGO",
                f"mapa/base '{bl['base']}' fica {bl['dur']:.2f} s contínuos (meta {r.meta_continuo:.1f} s).",
                bl["ini"], bl["fim"], "corte um pouco antes.")
    maior = max(blocos, key=lambda x: x["dur"])
    metricas["maior_trecho_continuo_s"] = round(maior["dur"], 2)
    metricas["base_mais_longa"] = maior["base"]

    por_base: dict[str, list[dict]] = {}
    for bl in blocos:
        por_base.setdefault(bl["base"], []).append(bl)
    for base, runs in por_base.items():
        if len(runs) <= r.max_aparicoes_base:
            continue
        extras = runs[r.max_aparicoes_base:]
        permitido = (
            len(runs) <= r.max_aparicoes_callback
            and all(x["callback"] and x["ini"] >= r.callback_apos_frac * D - _EPS for x in extras)
        )
        if permitido:
            inf("I_CALLBACK", f"base '{base}' volta {len(runs)}x: as extras são callback no terço final.",
                extras[0]["ini"], extras[-1]["fim"])
        else:
            err("E_BASE_REPETIDA",
                f"mapa/base '{base}' aparece {len(runs)} vezes (máx. {r.max_aparicoes_base}, ou "
                f"{r.max_aparicoes_callback} com callback no terço final).",
                extras[0]["ini"], extras[-1]["fim"],
                "troque o canvas/base; se for callback proposital, marque callback=true e deixe para o final.")
    metricas["bases_distintas"] = len(por_base)
    metricas["total_aparencias_base"] = len(blocos)

    # ---- 3. repetição de look e troca fraca entre beats
    combos: dict[tuple[str, str, str], list[Beat]] = {}
    pares: dict[tuple[str, str], list[Beat]] = {}
    for b in beats:
        combos.setdefault((b.base, b.forma, b.paleta), []).append(b)
        pares.setdefault((b.base, b.forma), []).append(b)
    for (base, forma, paleta), lista in combos.items():
        if len(lista) > 1:
            err("E_VISUAL_REPETIDO",
                f"look repetido (base={base}, forma={forma}, paleta={paleta}) em {len(lista)} beats "
                f"(t={', '.join(f'{x.t0:.2f}' for x in lista)} s).", lista[0].t0, lista[-1].t1,
                "mude ao menos a forma ou a paleta a cada volta — de preferência também a base.")
    for (base, forma), lista in pares.items():
        paletas = {x.paleta for x in lista}
        if len(lista) > 1 and len(paletas) > 1:
            ale("A_LOOK_PARECIDO",
                f"base+forma '{base}+{forma}' repetem {len(lista)}x; só a paleta muda.",
                lista[0].t0, lista[-1].t1, "troque também a forma (máscara/moldura) ou a base.")
    metricas["combos_visuais"] = len(combos)
    metricas["combos_repetidos"] = sum(1 for v in combos.values() if len(v) > 1)

    eixos = ("base", "linguagem", "forma", "paleta")
    for a, b in zip(beats, beats[1:]):
        mudos = [e for e in eixos if getattr(a, e) != getattr(b, e)]
        if len(mudos) < r.min_mudancas_adjacente:
            err("E_TROCA_FRACA",
                f"de {a.id}->{b.id} só muda {len(mudos)} eixo(s) ({', '.join(mudos) or 'nenhum'}); "
                f"mínimo {r.min_mudancas_adjacente} entre base, linguagem, forma e paleta.",
                b.t0, a.t1 if a.t1 > b.t0 else b.t1,
                "ex.: nova base + nova forma, ou nova linguagem + nova paleta.")

    # ---- 4. linguagens cartográficas
    dur_ling: dict[str, float] = {}
    for b in beats:
        dur_ling[b.linguagem] = dur_ling.get(b.linguagem, 0.0) + b.duracao
    req_ling = 1 if D < 10 else 2 if D < 20 else 3 if D < 45 else 4
    metricas["linguagens"] = len(dur_ling)
    if len(dur_ling) < req_ling:
        err("E_POUCAS_LINGUAGENS",
            f"só {len(dur_ling)} linguagem(ns) cartográfica(s) em {D:.1f} s (mínimo {req_ling}).",
            dica="alterne atlas político, satélite, campo/desenho, globo, coropleta, hexágonos etc.")
    dom = max(dur_ling.items(), key=lambda kv: kv[1]) if dur_ling else ("-", 0.0)
    share = dom[1] / D if D > 0 else 0.0
    metricas["linguagem_dominante"] = dom[0]
    metricas["share_linguagem_dominante"] = round(share, 2)
    if share > r.max_share_linguagem + _EPS:
        err("E_LINGUAGEM_DOMINANTE",
            f"linguagem '{dom[0]}' ocupa {share * 100:.0f}% do vídeo (máx. {r.max_share_linguagem * 100:.0f}%).",
            dica="distribua a duração entre mais linguagens.")
    i = 0
    while i < len(beats):
        j = i
        while j + 1 < len(beats) and beats[j + 1].linguagem == beats[i].linguagem:
            j += 1
        grupo = beats[i:j + 1]
        dur_g = sum(x.duracao for x in grupo)
        if len(grupo) > r.max_mesma_linguagem_seguida or dur_g > r.max_trecho_linguagem + _EPS:
            err("E_LINGUAGEM_SEGUIDA",
                f"'{grupo[0].linguagem}' seguida por {len(grupo)} beats / {dur_g:.2f} s "
                f"({grupo[0].id}..{grupo[-1].id}).", grupo[0].t0, grupo[-1].t1,
                f"alterne a linguagem (máx. {r.max_mesma_linguagem_seguida} beats e {r.max_trecho_linguagem:.1f} s).")
        i = j + 1

    # ---- 5. interações por beat e grupos obrigatórios
    usadas: set[str] = set()
    for b in beats:
        invalidas = [x for x in b.interacoes if x not in INTERACOES_VALIDAS]
        if invalidas:
            err("E_INTERACAO_DESCONHECIDA",
                f"beat {b.id}: interação(ões) fora do vocabulário: {', '.join(invalidas)}.", b.t0, b.t1,
                "use um nome de INTERACOES_VALIDAS (veja LEIA.md).")
        validas = [x for x in b.interacoes if x in INTERACOES_VALIDAS]
        if not validas:
            err("E_BEAT_SEM_INTERACAO",
                f"beat {b.id} ({b.t0:.2f}-{b.t1:.2f} s) não tem nenhuma dinâmica/interação.", b.t0, b.t1,
                "todo beat precisa de ao menos 1 interação (contorno, slider, destaque, tooltip, transição...).")
        usadas.update(validas)
    metricas["tipos_interacao"] = len(usadas)
    if D >= 20 and len(usadas) < r.min_tipos_interacao:
        err("E_POUCAS_INTERACOES",
            f"só {len(usadas)} tipo(s) de interação no vídeo (mínimo {r.min_tipos_interacao}).",
            dica="varie: contorno_animado, destaque_regiao, slider, spotlight, tooltip, mascara_forma...")
    if D >= r.min_duracao_grupos:
        for g, nomes in GRUPOS.items():
            if not (usadas & nomes):
                err("E_SEM_GRUPO",
                    f"o vídeo não usa nenhum recurso do grupo obrigatório '{GRUPO_ROTULO[g]}'.",
                    dica="inclua ao menos um beat com esse tipo de interação e registre em 'interacoes'.")

    # ---- 6. ganchos
    metricas["ganchos"] = len(ganchos)
    if not ganchos:
        err("E_SEM_GANCHO", "o plano não tem nenhum gancho.", dica="registre os ganchos em 'ganchos'.")
    else:
        for g in ganchos:
            if g.t < -0.01 or g.t > D + 0.01:
                err("E_GANCHO_FORA", f"gancho em t={g.t:.2f} s fora da duração ({D:.2f} s).", g.t, g.t)
            if g.tipo not in TIPOS_GANCHO:
                err("E_TIPO_GANCHO_INVALIDO", f"gancho em t={g.t:.2f} s com tipo desconhecido '{g.tipo}'.", g.t, g.t,
                    "use um tipo de TIPOS_GANCHO (veja LEIA.md).")
            if not g.texto.strip():
                ale("A_GANCHO_SEM_TEXTO", f"gancho em t={g.t:.2f} s ({g.tipo}) sem texto/rótulo.", g.t, g.t)
        g0 = ganchos[0]
        metricas["primeiro_gancho_s"] = round(g0.t, 2)
        if g0.t > r.primeiro_gancho + _EPS:
            err("E_GANCHO_INICIAL",
                f"1º gancho em t={g0.t:.2f} s (limite {r.primeiro_gancho:.2f} s; meta {r.meta_primeiro_gancho:.2f} s).",
                0.0, g0.t, "o frame 0 já precisa mostrar a pergunta/anomalia visual.")
        elif g0.t > r.meta_primeiro_gancho + _EPS:
            ale("A_GANCHO_INICIAL", f"1º gancho em t={g0.t:.2f} s (meta {r.meta_primeiro_gancho:.2f} s).", 0.0, g0.t)
        if g0.tipo not in TIPOS_ABERTURA:
            ale("A_ABERTURA_FRACA",
                f"1º gancho é do tipo '{g0.tipo}', não uma abertura forte ({', '.join(sorted(TIPOS_ABERTURA))}).",
                0.0, max(g0.t, 0.1))
        # lacunas entre ganchos; o CTA final, por definição, ocupa a tela até o fim
        pares_lacuna = [(ganchos[k], ganchos[k + 1].t) for k in range(len(ganchos) - 1)]
        if ganchos[-1].tipo != "cta":
            pares_lacuna.append((ganchos[-1], D))
        maior_lac = 0.0
        for g_ini, t_fim in pares_lacuna:
            a, b = g_ini.t, t_fim
            lac = b - a
            maior_lac = max(maior_lac, lac)
            if lac > r.intervalo_gancho + 1e-4:
                onde = "até o fim" if t_fim == D and g_ini is ganchos[-1] else f"até o próximo gancho ({b:.2f} s)"
                err("E_GANCHO_LACUNA",
                    f"{lac:.2f} s sem gancho de {a:.2f} s {onde} (máx. {r.intervalo_gancho:.1f} s).", a, b,
                    "insira um evento de gancho (pergunta, número, virada, pattern interrupt...) antes de 4 s.")
            elif lac > r.meta_intervalo_gancho + 1e-4:
                ale("A_GANCHO_LACUNA", f"lacuna de {lac:.2f} s sem gancho de {a:.2f} a {b:.2f} s "
                    f"(meta {r.meta_intervalo_gancho:.1f} s).", a, b)
        metricas["maior_lacuna_gancho_s"] = round(maior_lac, 2)
        densidade = len(ganchos) / D * 10.0 if D > 0 else 0.0
        metricas["ganchos_por_10s"] = round(densidade, 2)
        if densidade < r.min_ganchos_10s - _EPS:
            err("E_POUCOS_GANCHOS", f"{densidade:.1f} ganchos por 10 s (mínimo {r.min_ganchos_10s:.1f}).",
                dica="adicione mais eventos de gancho ao longo do vídeo.")
        tipos = {g.tipo for g in ganchos}
        metricas["tipos_gancho"] = len(tipos)
        if len(tipos) < r.min_tipos_gancho:
            err("E_POUCOS_TIPOS_GANCHO", f"só {len(tipos)} tipo(s) de gancho (mínimo {r.min_tipos_gancho}).",
                dica="alterne pergunta, anomalia_visual, numero, contraste, virada, pattern_interrupt, payoff, cta...")
        i = 0
        while i < len(ganchos):
            j = i
            while j + 1 < len(ganchos) and ganchos[j + 1].tipo == ganchos[i].tipo:
                j += 1
            if j - i + 1 > r.max_tipo_seguido:
                err("E_TIPO_REPETIDO", f"tipo de gancho '{ganchos[i].tipo}' repetido {j - i + 1}x seguidas "
                    f"(t={ganchos[i].t:.2f}..{ganchos[j].t:.2f} s).", ganchos[i].t, ganchos[j].t,
                    "varie o tipo do próximo gancho.")
            i = j + 1
        ctas = [g for g in ganchos if g.tipo == "cta"]
        if not ctas:
            err("E_SEM_CTA", "nenhum gancho de tipo 'cta' no plano.", dica="feche com pergunta específica ou escolha A/B.")
        else:
            cta = ctas[-1]
            if cta.t < r.cta_apos_frac * D - _EPS:
                err("E_CTA_ANTECIPADO", f"CTA em t={cta.t:.2f} s, antes dos últimos {100 - r.cta_apos_frac * 100:.0f}% "
                    f"do vídeo ({r.cta_apos_frac * D:.2f} s).", cta.t, cta.t)
            if not any(m in cta.texto.lower() for m in ("?", " ou ", "/", " vs ")):
                ale("A_CTA_GENERICO", f"CTA sem pergunta/escolha clara: '{cta.texto}'.", cta.t, cta.t,
                    "ex.: 'Norte ou Sul? Comenta aqui'.")

    # ---- 7. promessa x payoff
    if len(p.promessa.strip()) < 8:
        err("E_SEM_PROMESSA", "campo 'promessa' vazio/curto: registre a pergunta que abre o vídeo.",
            dica="ex.: 'É possível jogar futebol nos dois hemisférios no mesmo jogo?'")
    if p.payoff is None:
        err("E_SEM_PAYOFF", "campo 'payoff' ausente: registre onde e como a promessa é paga.",
            dica="ex.: {\"t\": 23.5, \"texto\": \"o gramado é cortado pela Linha do Equador\"}.")
    else:
        lo, hi = r.payoff_min_frac * D, r.payoff_max_frac * D
        if not (lo - _EPS <= p.payoff.t <= hi + _EPS):
            err("E_PAYOFF_FORA", f"payoff em t={p.payoff.t:.2f} s fora da janela {lo:.1f}-{hi:.1f} s.",
                p.payoff.t, p.payoff.t, "pague a promessa depois da virada, antes do CTA final.")
        if not any(g.tipo == "payoff" and abs(g.t - p.payoff.t) <= r.payoff_tolerancia for g in ganchos):
            err("E_PAYOFF_SEM_GANCHO", f"payoff em t={p.payoff.t:.2f} s não tem um gancho tipo 'payoff' "
                f"equivalente (tolerância {r.payoff_tolerancia:.1f} s).", p.payoff.t, p.payoff.t)
    if ganchos:
        aberturas = [g for g in ganchos if g.tipo in ("pergunta", "promessa", "contraste", "anomalia_visual")]
        if not aberturas or aberturas[0].t > 2.0:
            ale("A_SEM_LACUNA", "nenhuma pergunta/contraste/anomalia visual nos primeiros 2 s.",
                0.0, 2.0, "abra uma lacuna de curiosidade específica já no frame 0.")

    # ---- 8. duração dos beats (métrica + alerta se beat gigante sem troca)
    durs = [b.duracao for b in beats]
    metricas["beat_medio_s"] = round(_media(durs), 2)
    metricas["beat_mais_longo_s"] = round(max(durs), 2)

    rel = Relatorio("plano", p.titulo or "plano visual", len(erros) == 0, D, erros, alertas, infos, metricas)
    return rel


def exigir_plano(plano: Plano | dict | str | Path, regras: Regras | None = None,
                 sys_exit: bool = False, imprime: bool | str = "resumo") -> Relatorio:
    """Gate para usar no render. Reprova e interrompe antes de gerar qualquer vídeo.

    imprime: "resumo" (padrão: resumo + alertas), True (relatório completo), False (silencioso).
    sys_exit=True: em vez de levantar MapaRejeitadoError, encerra com SystemExit(2).
    """
    if isinstance(plano, (str, Path)) and not Path(plano).exists():
        rel = Relatorio("plano", str(plano), False, 0.0, erros=[Achado(
            "E_PLANO_AUSENTE", "ERRO", f"plano visual não encontrado: {plano}",
            dica="crie projetos/<slug>/plano_visual.json antes de renderizar (veja recursos/mapa-vivo/LEIA.md).")])
    else:
        rel = auditar_plano(plano, regras)
    if imprime is True or (not rel.aprovado and imprime != False):  # noqa: E712
        print(rel.texto(detalhado=True))
    elif imprime == "resumo":
        print(rel.linha_resumo())
        for a in rel.alertas:
            print("  " + a.linha())
    if not rel.aprovado:
        if sys_exit:
            raise SystemExit(2)
        raise MapaRejeitadoError(rel.texto(detalhado=True), rel)
    return rel


__all__ = [
    "Beat", "Gancho", "Payoff", "Plano", "Regras", "Achado", "Relatorio",
    "MapaRejeitadoError", "auditar_plano", "exigir_plano",
    "GRUPO_CONTORNO", "GRUPO_DESLIZANTE", "GRUPO_DESTAQUE", "GRUPOS", "GRUPO_ROTULO",
    "INTERACOES_VALIDAS", "INTERACOES_EXTRAS", "TIPOS_GANCHO", "TIPOS_ABERTURA",
]
