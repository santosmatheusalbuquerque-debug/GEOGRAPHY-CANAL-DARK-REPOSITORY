# -*- coding: utf-8 -*-
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import folhas as F

F.folhas(F.REF / '02 - O Pais Que Nao Existe - Transnistria (Codigo Fronteira).mp4',
         [dict(prefix='02_onset', fps=10.0, t0=0.0, t1=1.0)], cols=5, linhas=2, tile_w=216)
F.folhas(F.REF / '03 - E se o Brasil saisse navegando (Por Tras da Coisa).mp4',
         [dict(prefix='03_onset', fps=5.0, t0=0.0, t1=3.0)], cols=5, linhas=3, tile_w=216)
