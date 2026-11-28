"""Dez/26 · Vídeo 4 — Juros, inflação e salário mínimo.  (v2 com ajustes da Ketlen)"""
import sys, os
sys.path.insert(0, '/home/user/ketlenregistra/.claude/skills/edicao-reels/scripts')
from lib import *

words = load_words(4)
for i, w in enumerate(words):
    nx = words[i + 1]['w'] if i + 1 < len(words) else ''
    if w['w'] == '13' and nx == ',75':
        w['w'] = '13,75%'; w['e'] = words[i + 2]['e']; words[i + 1]['w'] = ''; words[i + 2]['w'] = ''
    if w['w'] == '4' and nx == ',63%.':
        w['w'] = '4,63%.'; w['e'] = words[i + 1]['e']; words[i + 1]['w'] = ''
    if w['w'] == '1' and nx == '.741':
        w['w'] = '1.741'; w['e'] = words[i + 1]['e']; words[i + 1]['w'] = ''
    if w['w'] == 'liga':
        w['w'] = 'liga um'
    if w['w'] == 'mês' and w['s'] > 60:
        w['w'] = 'MEI'
    if w['w'] == 'pro' and nx == '-labore':
        w['w'] = 'pró-labore'; words[i + 1]['w'] = ''
f = lambda p, a=0: find(words, p, a)
E, Z, S, B = [], [], [], []
END = 78.77
K = lambda t, v=0.9: S.append((t, 'clique1', v))
CNT = lambda t: S.append((t, 'count', 0.25))   # contagem mais baixa
TOP = 440

# ---- Gancho ACIMA da cabeça (2 linhas)
t_c = f('caixa em 2027')[0]; e_ = f('e quase ninguém')[0]
E.append(Combo(0.0, e_, [
    (0.0, [P('3 números', 124)]),
    (f('da economia')[0], [M('que mexem no seu caixa em', 30), M('2027', 30, hl=BLUE)]),
], cy=TOP, lead=-50))
B.append((0.0, e_)); K(0.0); K(f('da economia')[0])

# ---- 1. Juros: Selic
ta = f('Juros.')[0]; tb = f('Na prática,')[0]
fn1, h1 = number_fn('1 · Juros · Selic', 13.75, f('13,75%')[0], ta, dec=2, suf='%', sub='ao ano · parou de cair em novembro', source='Fonte: Banco Central', w=700)
E.append(Dynamic(ta, tb, fn1, 540, 272 + h1 / 2, mode='pop', behind=True, maxh=330))
K(ta); CNT(f('13,75%')[0])
ta = tb; tb = f('E os impostos')[0]
tt = [f('empréstimos,')[0], f('cheque especial')[0], f('antecipação de cartão')[0]]
fnt, ht = tag_list_fn('Continuam', ['Empréstimo', 'Cheque especial', 'Antecipação de cartão'], tt, ta, tag='CARO', w=820, title_it=' caros:')
E.append(Dynamic(ta, tb, lambda tr, ta=ta: fnt(tr), 540, 272 + ht / 2, mode='pop', behind=True, maxh=310))
for x in tt: K(x)
# imposto atrasado: acima da cabeça
a = f('E os impostos')[0]; b = f('pela Selic.')[1] + 0.3
E.append(Combo(a, b, [(a, [M('Imposto federal atrasado', 34)]), (f('corrigidos')[0], [P('corrigido pela', 84, it=True), P('Selic', 84, hl=BLUE)])], cy=TOP, lead=-48))
K(a); K(f('corrigidos')[0])
B.append((a, b))
a = f('Ou seja,')[0]; b = f('tem seu preço.')[1] + 0.35
E.append(BlackCard(a, b, [
    (a, [M('Deixar imposto pra depois', 36)]),
    (f('também tem')[0], [P('também tem', 100, it=True)]),
    (f('seu preço.')[0], [P('preço.', 120, color=RED)]),
], cy=880, lead=-12))
B.append((a - 0.05, b))
for x in [a, f('também tem')[0], f('seu preço.')[0]]: K(x)

# ---- 2. Inflação: IPCA
ta = f('Inflação.')[0]; tb = f('É um índice')[0]
fn2, h2 = number_fn('2 · Inflação · IPCA', 4.63, f('4,63%.')[0], ta, dec=2, suf='%', sub='acumulado em 12 meses', source='Fonte: IBGE', w=700)
E.append(Dynamic(ta, tb, fn2, 540, 272 + h2 / 2, mode='pop', behind=True, maxh=330))
K(ta); CNT(f('4,63%.')[0])
# custo: acima da cabeça
a = f('É um índice')[0]; t_cu = f('O seu custo')[0]; b = f('sobe sozinho.')[1] + 0.3
E.append(Combo(a, b, [(a, [M('Reajusta contrato de aluguel', 32)]), (t_cu, [P('o seu custo sobe sozinho.', 80, it=True)])], cy=TOP, lead=-48))
K(a); K(t_cu)
B.append((a, b))
a = f('Se o seu preço')[0]; b = f('margem diminui.')[1] + 0.3
E.append(Combo(a, b, [(a, [M('Se o preço não sobe junto,', 34)]), (f('a sua margem')[0], [P('a margem', 92, it=True), P('diminui.', 92)])], cy=TOP, lead=-46))
K(a); K(f('a sua margem')[0])
B.append((a, b))
Z.append((f('a sua margem')[0], b, 1.1, 860, 'punch'))

# ---- 3. Salário mínimo
ta = f('Terceiro.')[0]; tb = f('Isso mexe')[0]
t_now = f('Salário mínimo.')[0] + 0.3; t_27 = f('1.741')[0]
fns, hs = stats_fn([(1621, 'R$ ', '', '2026 · atual', t_now), (1741, 'R$ ', '', '2027 · previsão', t_27), (120, '+R$ ', '', 'alta de 7,4%', t_27 + 1.0)],
                   ta, w=880, title='3 · Salário mínimo', tag=False)
E.append(Dynamic(ta, tb, lambda tr, ta=ta: fns(tr), 540, 272 + hs / 2, mode='pop', behind=True, maxh=320))
K(ta); CNT(t_now); CNT(t_27); CNT(t_27 + 1.0)
note = render_line([('VALOR FINAL SAI EM DEZEMBRO', dict(fam='ms', w=800, size=26, track=3, color=WHITE, hl=RED))])[0]
E.append(Sprite(f('O valor final')[0], tb, note, 540, 272 + 320 + 30, mode='pop', shadow=False, behind=True)); K(f('O valor final')[0])
ta = f('Isso mexe')[0]; tb = f('Contabilidade não')[0] - 0.05
tt = [f('na folha,')[0], f('no piso')[0], f('boleto do MEI')[0], f('pró-labore mínimo.')[0]]
fnp, hp = steps_fn(['Folha', 'Piso salarial', 'Boleto do MEI', 'Pró-labore mínimo'], tt, ta, arrows=False, gapx=22, red={2})
E.append(Dynamic(ta, tb, fnp, 540, 290 + hp / 2, mode='up'))
for x in tt: K(x)

# ---- Fechamento
a = f('Contabilidade não')[0]; b = f('para trás.')[1] + 0.35
E.append(BlackCard(a, b, [(a, [M('Contabilidade não é só', 36)]), (f('olhar para trás.')[0], [P('olhar pra trás.', 110, it=True)])], cy=880, lead=-10))
B.append((a - 0.05, b)); K(a); K(f('olhar para trás.')[0])
ta = f('eu olho esses')[0]; tb = f('O seu preço de janeiro')[0]
tt = [ta, ta + 0.3, ta + 0.6]
fn3, h3 = steps_fn(['Juros', 'Inflação', 'Salário mínimo'], tt, ta, arrows=False, gapx=22, last_red=False)
E.append(Dynamic(ta, tb, fn3, 540, 290 + h3 / 2, mode='up'))
for x in tt: K(x, 0.8)
a = f('O seu preço de janeiro')[0]; b = f('economia de janeiro.')[1] + 0.3
E.append(Combo(a, b, [(a, [M('O seu preço de janeiro precisa caber', 30)]), (f('na economia')[0], [P('na economia de janeiro.', 80, it=True)])], cy=TOP, lead=-44))
K(a); K(f('na economia')[0])
B.append((a, b))

# ---- CTA: só texto (sem fundo); cliques em cada opção
a = f('Salva esse vídeo')[0]; tc = f('me conta,')[0]; tq = f('qual desses')[0]
E.append(Sprite(a, tc, text_label('Salva esse vídeo'), 540, 272 + 40, mode='pop', shadow=False)); K(a)
E.append(Sprite(tc, END, text_label('Qual pesa mais?'), 540, 272 + 40, mode='pop', shadow=False)); K(tc)
tt = [tq, tq + 0.25, tq + 0.5]
fn4, h4 = steps_fn(['Juros', 'Inflação', 'Salário mínimo'], tt, tq, arrows=False, gapx=22, last_red=False)
E.append(Dynamic(tq, END, fn4, 540, 272 + 100 + h4 / 2, mode='up'))
for x in tt: K(x, 0.8)
Z.append((a, END, 1.08, 'top', 'smooth'))

HL = {k: BLUE for k in ['Selic', 'Selic.', 'IPCA', '13,75%', '4,63%.', '1.741', 'MEI', '2027', 'Juros.', 'Inflação.', 'Salário']}
E.append(Subtitles(words, B, hl=HL))

if __name__ == '__main__':
    main(4, 'Dez_Video4_juros_inflacao_salario.mp4', E, Z, S)
