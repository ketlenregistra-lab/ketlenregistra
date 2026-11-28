"""Dez/26 · Vídeo 1 — Se eu fosse fechar o ano da minha empresa hoje.  (v2 com ajustes da Ketlen)"""
import sys, os
sys.path.insert(0, '/home/user/ketlenregistra/.claude/skills/edicao-reels/scripts')
from lib import *

words = load_words(1)
f = lambda p, a=0: find(words, p, a)
E, Z, S, B = [], [], [], []
END = 49.43
K = lambda t, v=0.9: S.append((t, 'clique1', v))     # clique da Ketlen
K2 = lambda t, v=0.9: S.append((t, 'clique2', v))    # 2º estilo (marcar checklist)
THIN = dict(w=300)                                      # Montserrat fininha

# ---- Gancho: "Se eu fosse fechar o ano da minha" acima da cabeça + "empresa" no peito
t_q = f('eu faria quatro coisas')[0]; t_e = f('empresa,')[0]
E.append(Combo(0.0, t_q, [(0.0, [M('Se eu fosse fechar o ano da minha', 34)])], cy=440)); K(0.0)
E.append(Combo(t_e, t_q, [(t_e, [P('empresa', 120, it=True)])], cy=1340)); K(t_e)
# ---- "eu faria / 4 coisas" (2 linhas; "nessa ordem" vai pra legenda)
t4 = f('quatro coisas')[0]
E.append(Combo(t_q, f('nessa ordem.')[0], [(t_q, [M('Eu faria', 40, w=400)]), (t4, [P('4 coisas', 140)])], cy=1340, lead=-52))
K(t_q); K(t4)
B.append((0.0, f('nessa ordem.')[0] - 0.02))
Z.append((t4, f('nessa ordem.')[1], 1.1, 860, 'punch'))

# ---- Checklist atrás dela (som só quando marca)
items = ['Relatório mês a mês', 'O pior mês e o porquê', 'O que já vence em janeiro', 'Metas que saem do papel']
t1 = f('Número 1,')[0]; t2 = f('2, olhava')[0]; t3 = f('3, olhava')[0]; t4c = f('4, faria')[0]
fn, h = checklist_fn('Fechando', items, [t1, t2, t3, t4c], 0, title_it=' o ano:', row=56)
def show_check(ta, tb, tick):
    E.append(Dynamic(ta, tb, lambda tr, ta=ta: fn(tr + ta), 540, 272 + h / 2, mode='pop', behind=True, maxh=300))
    K2(tick)

show_check(t1 - 0.1, f('Quanto', t1)[0] - 0.05, t1)
# entrou → saiu → sobrou
ta = f('Quanto', t1)[0]; tb = f('2, olhava')[0] - 0.05
tt = [f('Quanto entrou?')[0], f('Quanto saiu?')[0], f('E quanto sobrou?')[0]]
fns, hs = steps_fn(['Entrou', 'Saiu', 'Sobrou'], tt, ta, arrows=True, gapx=50)
E.append(Dynamic(ta, tb, fns, 540, 300 + hs / 2, mode='up'))
for x in tt: K(x)
a, b = f('Sem achismo.')
E.append(Combo(a, b + 0.35, [(a, [M('Sem', 36, **THIN)]), (a + 0.15, [P('achismo.', 120, it=True)])], cy=1340, lead=-50))
B.append((a, b + 0.35)); K(a); Z.append((a, b + 0.35, 1.12, 860, 'punch'))

show_check(t2 - 0.05, f('qual foi o pior')[0], t2)
# gráfico do pior mês (ilustrativo)
ta = f('qual foi o pior')[0]; tb = t3 - 0.05
fnm, hm = months_fn(ta, ta + 0.1, f('pior mês')[0])
E.append(Dynamic(ta, tb, fnm, 540, 272 + hm / 2, mode='pop', behind=True, maxh=300)); K(ta)
# "quase sempre / a resposta" — 2 linhas, mais baixo (longe do rosto); "está bem ali" vai pra legenda
a = f('Quase sempre')[0]; t_r = f('a resposta')[0]
E.append(Combo(a, f('está bem ali.')[0], [(a, [M('Quase sempre', 36)]), (t_r, [P('a resposta', 104, it=True)])], cy=1370, lead=-50))
B.append((a, f('está bem ali.')[0] - 0.02)); K(a); K(t_r)

show_check(t3 - 0.05, f('contratado para janeiro.')[0], t3)
ta = f('contratado para janeiro.')[0]; tb = f('Reajuste de aluguel,')[0]
fc, hc = calendar_fn(2027, 1, [(1, ta + 0.3, '')], ta, w=760, ch=58, note='o que já está contratado')
E.append(Dynamic(ta, tb, fc, 540, 272 + hc / 2, mode='pop', big=True, maxh=400)); K(ta)
ta = tb; tb = t4c - 0.05
tt = [ta, f('parcelas,')[0], f('impostos')[0], f('férias de funcionário.')[0]]
fns2, hs2 = steps_fn(['Reajuste de aluguel', 'Parcelas', 'Impostos', 'Férias'], tt, ta, arrows=False, gapx=22, last_red=False)
E.append(Dynamic(ta, tb, fns2, 540, 290 + hs2 / 2, mode='up'))
for x in tt: K(x)

show_check(t4c - 0.05, f('aquelas metas')[0], t4c)
# "metas que nunca saem do papel" ACIMA da cabeça; some quando entra o card 2027
a = f('metas que nunca')[0]; t_p = f('saem do papel')[0]; t27 = f('para melhorar o seu')[0]
E.append(Combo(a, t27, [(a, [M('Metas que nunca', 36)]), (t_p, [P('saem do papel', 104, it=True)])], cy=440, lead=-50))
K(a); K(t_p)
B.append((a, t27))
tb = f('Eu falo isso')[0] - 0.05
card = bigline_card([[('2027', dict(fam='pf', w=700, size=130, color=WHITE))],
                     [('UMA COISA SÓ PRA MELHORAR', dict(fam='ms', w=700, size=24, track=2, color=(205, 215, 240)))]], w=620, pad=14, top=10)
E.append(Sprite(t27, tb, card, 540, 272 + card.height / 2, mode='pop', behind=True)); K(t27)

# ---- Virada: fundo BRANCO, letras azuis, "minha" vermelho
a = f('Eu falo isso')[0]; b = f('ser minha.')[1] + 0.45
t_m = f('mas eu só levei')[0]; t_e2 = f('depois que a empresa')[0]; t_mi = f('ser minha.')[0]
E.append(BlackCard(a, b, [
    (a, [M('Eu falo isso pra cliente há anos,', 34, color=BLUE)]),
    (t_m, [P('mas só levei a sério', 84, it=True, color=BLUE)]),
    (t_e2, [P('quando a empresa', 84, color=BLUE)]),
    (t_mi - 0.4, [P('virou', 84, color=BLUE), P('minha.', 84, it=True, color=RED)]),
], cy=860, lead=-14, color=(255, 255, 255)))
B.append((a - 0.05, b))
for x in [a, t_m, t_e2, t_mi - 0.4]: K(x)

# ---- CTA: só o texto "SALVA ESSE VÍDEO" (sem fundo) + card 1 hora
a = f('Salva esse vídeo')[0]
E.append(Sprite(a, END, text_label('Salva esse vídeo'), 540, 272 + 40, mode='pop', shadow=False)); K(a)
t_h = f('uma hora')[0]
card2 = bigline_card([[('1 hora', dict(fam='pf', w=700, size=96, color=WHITE))],
                      [('NA SEMANA QUE VEM', dict(fam='ms', w=700, size=24, track=2, color=(205, 215, 240)))]], w=520, pad=10, top=8)
E.append(Sprite(t_h, END, card2, 540, 272 + 100 + card2.height / 2, mode='pop', behind=True)); K(t_h)
Z.append((a, END, 1.06, 860, 'slow'))

E.append(Subtitles(words, B))

if __name__ == '__main__':
    main(1, 'Dez_Video1_fechar_o_ano.mp4', E, Z, S)
