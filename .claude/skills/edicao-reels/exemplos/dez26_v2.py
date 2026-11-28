"""Dez/26 · Vídeo 2 — Tipos de empresário em dezembro (trend/humor).  (v2 com ajustes da Ketlen)"""
import sys, os
sys.path.insert(0, '/home/user/ketlenregistra/.claude/skills/edicao-reels/scripts')
from lib import *

words = fix_words(load_words(2), {'sexta': 'cesta', 'natal': 'Natal', 'Se': 'E'})
f = lambda p, a=0: find(words, p, a)
E, Z, S, B = [], [], [], []
END = 29.57
K = lambda t, v=0.9: S.append((t, 'clique1', v))

# ---- Título acima da cabeça: "em dezembro" menor e mais perto da linha de cima
E.append(Combo(0.0, 3.78, [
    (0.0, [M('Tipos de empresário', 40)]),
    (0.35, [P('em dezembro', 84, it=True)]),
], cy=430, lead=-56))
K(0.0); K(0.35)

# ---- Cada tipo: nome DIGITADO acima da cabeça, só com o som de teclado da Ketlen
tipos = [(3.80, 6.05, 'Tipo 1', 'O otimista'), (6.05, 10.55, 'Tipo 2', 'O festeiro'), (10.55, 14.62, 'Tipo 3', 'O sumido'),
         (14.62, 19.05, 'Tipo 4', 'O da caixa de sapato'), (19.05, 25.45, 'Tipo 5', 'O raro')]
for t0, t1, num, nome in tipos:
    te = t0 + 0.12 + 0.07 * len(nome)
    sz = 104 if len(nome) < 14 else 84
    E.append(Combo(t0, t1, [
        (t0, [M(num, 30)]),
        (t0 + 0.12, [P(nome, sz, it=True)], {'type': (t0 + 0.12, te)}),
    ], cy=430, lead=-40))
    S += type_keys(t0 + 0.12, te, nome)

# "Olhou o caixa? Não." — o NÃO em destaque, na mesma letra dos nomes
a, b = f('não.')
E.append(Combo(a, b + 0.45, [(a, [P('Não.', 130, it=True)], {'anim': 'pop'})], cy=1340)); K(a)
B.append((a - 0.02, b + 0.45))
# "Seja esse." em destaque
a, b = f('Seja esse.')
E.append(Combo(a, b + 0.35, [(a, [P('Seja esse.', 120, it=True)], {'anim': 'pop'})], cy=1340)); K(a)
B.append((a - 0.02, b + 0.35)); Z.append((a, b + 0.35, 1.14, 860, 'punch'))
Z.append((10.55, 14.62, 1.08, 860, 'slow'))
Z.append((14.62, 19.05, 1.06, 860, 'slow'))

# ---- CTA: tudo ACIMA da cabeça (sem zoom, nada perto do rosto)
a = f('E comenta aqui,')[0]
E.append(Sprite(a, END, icon_pill_img('comment', 'Comenta aqui'), 540, 272 + 55, mode='pop')); K(a)
tq = f('qual deles')[0]
tt = [tq + 0.15 * k for k in range(5)]
fns, hs = steps_fn(['O otimista', 'O festeiro', 'O sumido', 'O da caixa de sapato', 'O raro'], tt, tq, arrows=False, gapx=20, last_red=True)
E.append(Dynamic(tq, END, fns, 540, 272 + 120 + hs / 2, mode='up'))
for x in tt: K(x, 0.8)
# a fala do CTA vai num combo de 2 linhas mais baixo, longe do rosto
t_s = f('Sem mentir.')[0]
E.append(Combo(tq, END, [(tq, [M('Qual deles você é?', 36)]), (t_s, [P('sem mentir.', 100, it=True)])], cy=1370, lead=-50))
K(t_s); B.append((a, END))

E.append(Subtitles(words, B))

if __name__ == '__main__':
    main(2, 'Dez_Video2_tipos_de_empresario.mp4', E, Z, S)
