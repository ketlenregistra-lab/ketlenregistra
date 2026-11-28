"""Dez/26 · Vídeo 5 — O que 2026 me ensinou como empresária (Natal).  (v2 com ajustes da Ketlen)"""
import sys, os
sys.path.insert(0, '/home/user/ketlenregistra/.claude/skills/edicao-reels/scripts')
from lib import *

# cards e pílulas no vermelho da blusa (Natal) — azul não combina neste vídeo
WINE = (122, 14, 32)  # vinho da blusa
THEME['card'] = WINE; THEME['accent'] = WINE

words = fix_words(load_words(5), {'descer': 'crescer', 'manejamento': 'planejamento'})
f = lambda p, a=0: find(words, p, a)
E, Z, S, B = [], [], [], []
END = 59.3
PINK = (255, 190, 190)
K = lambda t, v=0.9: S.append((t, 'clique1', v))
TOP = 440


def licao(t0, t1, n, txt):
    card = bigline_card([[(f'{n}', dict(fam='pf', w=700, size=84, color=PINK)), (txt, dict(fam='pf', w=500, it=True, size=60, color=WHITE))]],
                        w=760, pad=6, top=2)
    E.append(Sprite(t0, t1, card, 540, 272 + card.height / 2, mode='pop', behind=True)); K(t0)
    return card.height


def combo2(a, b, top_runs, t2, bot_runs, cy, lead=-50, block=True):
    """Sempre 2 linhas: de cima (Montserrat) + de baixo (Playfair)."""
    E.append(Combo(a, b, [(a, top_runs), (t2, bot_runs)], cy=cy, lead=lead)); K(a); K(t2)
    if block: B.append((a, b))


# ---- Gancho: "Hoje eu quero te contar / 3 coisas que" acima da cabeça; "2026 / me ensinou como empresária" no peito/barriga
e_ = f('Aprendi que valorizar')[0] - 0.05
combo2(0.0, e_, [M('Hoje eu quero te contar', 34)], f('3 coisas')[0], [P('3 coisas que', 92, it=True)], TOP)
combo2(f('2026')[0], e_, [P('2026', 140)], f('me ensinou')[0], [M('me ensinou como empresária', 32)], 1325, lead=-30)
Z.append((f('2026')[0], e_, 1.08, 860, 'punch'))

# ---- Lição 1
licao(f('Aprendi que valorizar')[0], f('Ser empresária')[0] - 0.05, 1, ' Dizer não também é valorizar')
a = f('significa dizer não')[0]; t_e = f('e estabelecer')[0]
combo2(f('também significa')[0], t_e, [M('Valorizar meu trabalho é', 32)], f('dizer não')[0], [P('dizer não', 110, it=True)], 1340)
combo2(t_e, f('limites.')[1] + 0.3, [M('e estabelecer', 34)], f('limites.')[0], [P('limites.', 110, it=True)], 1340)

# ---- Lição 2
licao(f('Ser empresária')[0], f('Não adianta')[0] - 0.05, 2, ' Decidir com coragem')
a = f('Ser empresária')[0]
combo2(a, f('difíceis.')[1] + 0.3, [M('Ser empresária é tomar', 34)], f('decisões difíceis.')[0], [P('decisões difíceis.', 92, it=True)], 1340)
Z.append((f('Nem sempre')[0], f('escolhas certas,')[1], 1.08, 860, 'slow'))
a = f('mas precisamos')[0]
combo2(a, f('coragem')[1] + 0.5, [M('Mas é preciso ter', 34)], f('coragem')[0], [P('coragem', 124, it=True)], 1340)

# ---- Lição 3
h3 = licao(f('Não adianta')[0], f('Trabalhar muito')[0] - 0.05, 3, ' Crescer com organização')
a = f('Não adianta')[0]
combo2(a, f('sem organização.')[1] + 0.3, [M('Não adianta crescer', 34)], f('sem organização.')[0], [P('sem organização.', 96, it=True)], 1340, lead=-46)
ta = f('processo,')[0]; tb = f('Trabalhar muito')[0] - 0.05
tt = [ta, f('planejamento')[0], f('gestão.')[0]]
fnp, hp = steps_fn(['Processo', 'Planejamento', 'Gestão'], tt, ta, arrows=False, gapx=22, last_red=False)
E.append(Dynamic(ta, tb, fnp, 540, 272 + h3 + 12 + hp / 2, mode='up', behind=True))
for x in tt: K(x)
# tela com fundo vermelho (cor da blusa), letras brancas
a = f('Trabalhar muito')[0]; b = f('estar crescendo.')[1] + 0.4
E.append(BlackCard(a, b, [
    (a, [M('Trabalhar muito', 38)]),
    (f('não significa')[0], [P('não significa', 96, it=True)]),
    (f('estar crescendo.')[0], [P('estar crescendo.', 100)]),
], cy=880, lead=-12, color=WINE))
B.append((a - 0.05, b))
for x in [a, f('não significa')[0], f('estar crescendo.')[0]]: K(x)

# ---- Bastidores: acima da cabeça
a = f('a contadora')[0]
combo2(a, f('por trás')[0], [M('A contadora', 34)], f('e a empresária')[0], [P('e a empresária', 96, it=True)], TOP)
a = f('Obrigada')[0]; b = f('desse lado.')[1] + 0.3
combo2(a, b, [P('Obrigada', 120, it=True)], f('por vocês')[0], [M('por estarem desse lado', 32)], 1340, lead=-36)
Z.append((a, b, 1.1, 860, 'smooth'))

# ---- CTA: só o título, sem borda e sem ícone
a = f('E você?')[0]
E.append(Sprite(a, END, text_label('O que 2026 te ensinou?'), 540, 272 + 40, mode='pop', shadow=False)); K(a)
Z.append((a, END, 1.06, 860, 'slow'))

E.append(Subtitles(words, B))

if __name__ == '__main__':
    pv = tuple(map(float, sys.argv[1:3])) if len(sys.argv) > 2 else None
    out = os.path.join(ROOT, 'out', 'Dez_Video5_o_que_2026_me_ensinou.mp4' if not pv else 'preview_v5.mp4')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    render('v5', os.path.join(ROOT, 'src', 'v5.mov'), E, Zooms(Z), S, out, preview=pv,
           music=(os.path.join(ROOT, 'sfx', 'musica_natal.wav'), 0.10))
    print(out)
