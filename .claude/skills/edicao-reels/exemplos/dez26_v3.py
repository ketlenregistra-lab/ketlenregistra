"""Dez/26 · Vídeo 3 — Reforma tributária: o que muda em janeiro.  (v2 com ajustes da Ketlen)"""
import sys, os
sys.path.insert(0, '/home/user/ketlenregistra/.claude/skills/edicao-reels/scripts')
from lib import *

words = load_words(3)
for w in words:  # "não" foi erro de transcrição (checado sem prompt: "essas notas fiscais vão mudar")
    if w['w'] == 'não' and w['s'] < 4:
        w['w'] = ''
    if w['w'] == 'simples,':
        w['w'] = 'Simples,'
for i, w in enumerate(words):
    if w['w'] == '0' and words[i + 1]['w'] == ',1':
        w['w'] = '0,1%'; w['e'] = words[i + 2]['e']; words[i + 1]['w'] = ''; words[i + 2]['w'] = ''
f = lambda p, a=0: find(words, p, a)
E, Z, S, B = [], [], [], []
END = 62.97
K = lambda t, v=0.9: S.append((t, 'clique1', v))
K2 = lambda t, v=0.9: S.append((t, 'clique2', v))
TOP = 440      # combinações sem gráfico: acima da cabeça (parede vazia)
SUBY = 1385    # legendas mais baixas (longe do queixo/pescoço)

# ---- "Divos," + gancho em 2 linhas, acima da cabeça
a, b = f('Divos,')
E.append(Combo(a, f('daqui duas')[0], [(a, [P('Divos,', 120, it=True)], {'anim': 'pop'})], cy=TOP)); K(a)
B.append((a, b + 0.05))
a = f('daqui duas semanas')[0]; t_n = f('essas notas fiscais')[0]
E.append(Combo(a, f('e ninguém')[0], [(a, [M('Daqui a 2 semanas', 38)]), (t_n, [P('a nota fiscal vai mudar.', 84, it=True)])], cy=TOP, lead=-50))
K(a); K(t_n)
B.append((a, f('e ninguém')[0]))

# ---- 1º/01/2027: calendário atrás dela
ta = f('1º de janeiro')[0]; tb = f('começa a cobrança')[0] + 0.3
fc, hc = calendar_fn(2027, 1, [(1, ta + 0.4, '')], ta, w=760, ch=58, note='começa a cobrança da CBS')
E.append(Dynamic(ta, tb, fc, 540, 272 + hc / 2, mode='pop', big=True, maxh=400)); K(ta)
ta = tb; tb = f('Ele substitui')[0]
card = bigline_card([[('CBS', dict(fam='pf', w=700, size=140, color=WHITE))],
                     [('O NOVO IMPOSTO FEDERAL', dict(fam='ms', w=700, size=24, track=2, color=(205, 215, 240)))]], w=600, pad=14, top=10)
E.append(Sprite(ta, tb, card, 540, 272 + card.height / 2, mode='pop', behind=True)); K(ta)
ta = tb; tb = f('O IBS substitui')[0]
fr1, hr1 = replace_fn(['PIS', 'COFINS'], 'CBS', f('deixar de existir.')[0], ta + 0.6, ta, title='deixam de existir')
E.append(Dynamic(ta, tb, fr1, 540, 272 + hr1 / 2, mode='pop', behind=True))
K(ta); K(ta + 0.6); K(f('deixar de existir.')[0])
ta = tb; tb = f('Em 2027,')[0]
fr2, hr2 = replace_fn(['ICMS', 'ISS'], 'IBS', f('ICMS')[0] + 0.2, ta + 0.2, ta, title='o IBS substitui')
E.append(Dynamic(ta, tb, fr2, 540, 272 + hr2 / 2, mode='pop', behind=True))
K(ta + 0.2); K(f('ICMS')[0] + 0.2)
# 0,1% girando — som de contagem mais baixo
ta = tb; tb = f('A cobrança da alíquota')[0]
fn1, hn1 = number_fn('IBS em 2027 e 2028', 0.1, f('0,1%')[0], ta, dec=1, suf='%', sub='alíquota de teste', w=640)
E.append(Dynamic(ta, tb, fn1, 540, 272 + hn1 / 2, mode='pop', behind=True))
K(ta); S.append((f('0,1%')[0], 'count', 0.25))
ta = tb; tb = f('Na prática')[0]
tt = [ta, f('2029')[0], f('2033.')[0]]
fns, hs = steps_fn(['2027–2028: 0,1%', '2029', '2033'], tt, ta, arrows=True, gapx=50)
E.append(Dynamic(ta, tb, fns, 540, 290 + hs / 2, mode='up'))
for x in tt: K(x)
a = f('alíquota de fato do IBS')[0]; t9 = f('2029')[0]
E.append(Combo(a, f('2033.')[1] + 0.3, [(a, [M('Alíquota de fato do IBS', 34)]), (t9, [P('de 2029 a', 80, it=True), P('2033', 80)])], cy=SUBY - 20, lead=-48))
B.append((a, f('2033.')[1] + 0.3)); K(a); K(t9)

# ---- Na prática: checklist (sem tag), clique a cada check
ta = f('Na prática')[0]; tb = f('E se sua empresa')[0] - 0.05
tt = [f('Notas fiscais com')[0], f('preço que precisa')[0], f('contrato longo')[0]]
fnc, hcl = checklist_fn('Na prática,', ['Nota fiscal com campos novos', 'Preço que precisa ser revisto', 'Contrato longo pra olhar'], tt, 0, title_it=' 3 coisas:', row=56)
E.append(Dynamic(ta, tb, lambda tr, ta=ta: fnc(tr + ta), 540, 272 + hcl / 2, mode='pop', behind=True, maxh=290))
Z.append((ta, tb, 1.08, 'top', 'smooth'))
for x in tt: K2(x)

# ---- Simples: só 2 linhas, acima da cabeça; "a mudança chega de outro jeito" vai sozinha na legenda
a = f('E se sua empresa')[0]; t_s = f('Simples,')[0]
E.append(Combo(a, f('a mudança chega')[0] + 0.6, [(a, [M('Se a sua empresa é do', 36)]), (t_s, [P('Simples,', 110, it=True)])], cy=TOP, lead=-50))
K(a); K(t_s)
B.append((a, f('a mudança chega')[0] - 0.02))

# ---- Tela preta: maior, entradas diferentes, clique; "preço" com som de dinheiro
a = f('Você não precisa')[0]; b = f('no seu preço.')[1] + 0.5
t_l = f('a lei inteira,')[0]; t_p = f('você precisa saber')[0]; t_pr = f('no seu preço.')[0]
E.append(BlackCard(a, b, [
    (a, [M('Você não precisa entender', 42)], {'anim': 'left'}),
    (t_l, [P('a lei inteira.', 120, it=True)], {'anim': 'pop'}),
    (t_p, [M('Precisa saber o que muda', 42, color=RED)], {'anim': 'left'}),
    (t_pr, [P('no seu preço.', 128)], {'anim': 'pop'}),
], cy=860, lead=-10))
B.append((a - 0.05, b))
for x in [a, t_l, t_p, t_pr]: K(x)
S.append((f('preço.', t_pr)[0], 'money', 0.35))
a = f('E isso a gente')[0]
Z.append((a, f('faz junto.')[1] + 0.2, 1.12, 860, 'smooth'))   # sem som aqui

# ---- CTA: só o texto, um pouco mais baixo
a = f('Salva esse vídeo')[0]
E.append(Sprite(a, END, text_label('Salva e manda pro sócio'), 540, 272 + 40 + 60, mode='pop', shadow=False)); K(a)
Z.append((a, END, 1.06, 860, 'slow'))

HL = {k: RED for k in ['CBS,', 'PIS', 'COFINS,', 'IBS', 'ICMS', 'ISS.', '2027', '2027,', '2028.', '2029', '2033.', '0,1%', 'Simples,']}
E.append(Subtitles(words, B, hl=HL, y=SUBY))

if __name__ == '__main__':
    main(3, 'Dez_Video3_reforma_tributaria.mp4', E, Z, S)
