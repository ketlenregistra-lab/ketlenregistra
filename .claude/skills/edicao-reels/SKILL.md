---
name: edicao-reels
description: Edita Reels (9:16) no padrão Ketlen Digital — legendas palavra a palavra, combinações de duas fontes, telas pretas de destaque, cards/gráficos na identidade do cliente (inclusive como camada ATRÁS da pessoa), zooms e efeitos sonoros de clique/pop/teclado, tudo dentro da grade segura do Instagram e nunca sobre o rosto. Use SEMPRE que a usuária pedir para editar vídeo, Reels, legendar vídeo, colocar efeito sonoro, "editar no padrão", "editar igual os da Julia", ou mandar uma pasta do Drive com vídeos + roteiros para edição.
---

# Edição de Reels — padrão Ketlen Digital

Padrão aprovado na edição dos 5 Reels da Julia Roque (contadora), novembro/2026.
O motor de edição está em `scripts/` e os 5 vídeos aprovados estão em `exemplos/` como referência
de como cada recurso foi usado. Leia um exemplo antes de escrever um vídeo novo.

## Regras de ouro (a usuária cobra isso)

1. **NÃO CORTAR NADA e NÃO MEXER NA COR.** Ela entrega os vídeos já cortados e com cor tratada.
   A duração final é exatamente a do arquivo recebido.
2. **NADA PERTO DO ROSTO OU DA BOCA.** Legendas e combinações ficam no peito (y ≈ 1300–1360);
   cards ficam na parede acima da cabeça (y 272–630) ou ATRÁS da pessoa (camada).
3. **TUDO DENTRO DA GRADE do Instagram** (`assets/grade_instagram.jpg`, em 1080×1920):
   x 88–995, y 262–1459; abaixo de y 1070 a borda direita é x 928 (botões do Reels).
   Rode `scripts/check.py` com a grade desenhada e confira antes de entregar.
4. **Sem emojis.** Nunca.
5. **Efeito sonoro nunca mais alto que a voz.** `SFX_GAIN = 0.55` global em `lib.py`;
   o loudness final deve ficar igual ao original (≈ -14 LUFS — medir com `ebur128`).
6. **Legenda acompanhando a fala em todos os vídeos**, menos onde ela pedir silêncio
   (ex.: reação/expressão da pessoa numa trend) e onde houver combo/tela preta.

## Efeitos sonoros (preferência dela — atualizado dez/2026)

**Use os sons DELA** (em `assets/sfx/`, copie para `sfx/` do projeto): `clique1.wav`, `clique2.wav`
e `keyboard.wav`. Ela NÃO quer os sons sintéticos (`click`, `pop`, `key`, `notify`, `ding`, `whoosh`):
"todo mundo que edita no Claude usa, fica muito comum".

| Situação | Som |
|---|---|
| Card / bloco / gráfico / pílula / item aparecendo | `clique1` |
| Cada linha de combinação de fontes surgindo | `clique1` |
| Marcar item do checklist | `clique2` (e SÓ na marcação — nada quando o card aparece) |
| Texto digitado letra por letra | `type_keys()` → `keyboard.wav` cobrindo o tempo da digitação (sem clique extra antes) |
| Números girando | `count` **baixo (0.25)** — ela achou alto, competindo com a voz |
| Falar de preço/dinheiro | `money` baixo (0.35) |
| Música de fundo (ex.: Natal) | `render(..., music=(wav, 0.10))` — `musica_natal.py` gera "Noite Feliz" (domínio público) |

**Um som por evento.** Nunca dois sons no mesmo elemento. Momento sem elemento novo = sem som
(ex.: zoom em "isso a gente faz junto" fica mudo).

## Tipografia e combinações

- Duas fontes da marca (Julia: **Montserrat** + **Playfair Display**).
- **SEMPRE 2 LINHAS**: linha de cima Montserrat caixa alta (pode ser fininha `w=300`) + linha de baixo
  Playfair (normal/itálico). **Nunca 3 ou 4 linhas** ("fica muito feio", "fica desalinhado").
  O resto da frase vai para a legenda normal em seguida.
- **Onde**: combinação SEM gráfico na tela → **acima da cabeça** (`cy≈440`, parede vazia) e a legenda
  daquele trecho fica bloqueada (não duplicar o texto). Com gráfico no topo → no peito, mais baixo
  (`cy 1340–1370`). Pode dividir: parte de cima acima da cabeça e a palavra-chave no peito
  (ex.: "Se eu fosse fechar o ano da minha" em cima, "empresa" embaixo).
- **Linhas juntas**: `lead=-46` a `-56`; a linha de baixo menor quando a de cima é o título.
- Legendas comuns: se o enquadramento deixa o queixo baixo, desça (`Subtitles(..., y=1385)`).
- Palavra-chave técnica (CBS, IBS, ICMS, Selic, IPCA, MEI, %, anos) → `Subtitles(..., hl={...})` com
  fundo vermelho (roupa escura) ou azul (roupa vermelha).
- Palavra de efeito numa trend ("Não.", "Seja esse.") → Playfair itálico grande com `{'anim': 'pop'}` + clique.
- "Divos," / saudação no início → aparece escrita (Playfair itálico) acima da cabeça.
- **Cor**: texto vermelho nunca sobre roupa vermelha (fica ilegível) → use branco/itálico.

## Telas pretas (BlackCard)

Frase-chave do vídeo em tela cheia, linhas surgindo no tempo da fala, `clique1` por linha.
- Fundo pode variar: preto; **branco com letras azuis e destaque vermelho** (`color=(255,255,255)`);
  ou a cor da roupa dela (`color=WINE`) com letras brancas.
- Animações de entrada variadas por linha: `{'anim': 'left'}`, `{'anim': 'pop'}`, `{'type': (t0, t1)}`.
- Frases importantes podem ser maiores (Montserrat 42 / Playfair 120+).

## Cards e gráficos (cores da marca: azul `BLUE`, vermelho `RED`, branco)

Disponíveis em `lib.py`: `checklist_fn` (vai marcando no tempo da fala), `bars_fn` (gráfico de barras),
`calendar_fn` (calendário com dias circulados), `calculator_img`, `question_box_img` (caixinha estilo
pergunta do Instagram, aceita `nchars` para digitar), `comment_img`, `input_bar_img`, `tax_img`,
`steps_fn` (pílulas / linha do tempo), `tag_list_fn` (lista com etiqueta URGENTE), `stats_fn`
(números contando), `provision_fn`, `bigline_card`.

- **Camada atrás da pessoa** (recorte MODNet em `matte.py`): use `behind=True` (ou `big=True` para
  calendário/ilustração). Ela adorou o calendário atrás da cabeça. Mantenha visível o que importa
  (dia circulado, número). Tamanho: calendário `maxh≈380–430` (ela pediu menores que 540).
- Card com TEXTO para ler atrás da cabeça: reduza (`maxh 255–320`) e, se a cabeça ainda tapar,
  zoom `'top'` 1.1–1.15 para descer a pessoa. Confira no check.
- **Sem "JULIA ROQUE // CONTADORA"** em nenhum card (já é o padrão: `card_base(tag=False)`). Cards compactos.
- **Cor dos cards combina com a ocasião/roupa**: `THEME['card'] = (150, 20, 42)` (vinho/vermelho da blusa)
  no vídeo de Natal; azul da marca no resto.
- **CTA** ("Salva esse vídeo", "Qual pesa mais?", "O que 2026 te ensinou?"): **só o texto** em caixa alta
  (`text_label()`), sem pílula branca, sem borda e sem ícone.
- Números da economia: `number_fn` (gira com vírgula: 13,75%, 4,63%, 0,1%) e `stats_fn` (comparação
  ex.: salário mínimo R$ 1.621 → R$ 1.741 = +R$ 120 / 7,4%). Pesquise o valor atual quando pedir
  "quanto está hoje". Fonte pequena no card (Banco Central, IBGE).
- Outros: `replace_fn` (impostos que saem riscados → imposto novo), `months_fn` (pior mês),
  `icon_pill_img('comment', ...)` (ícone de comentário do Instagram — usar só se ela pedir ícone).
- Um elemento sai quando o próximo entra (não empilhar combinação em cima de card).
- Mostre o elemento no MOMENTO em que a pessoa fala dele (ex.: calendário do CTA só em
  "vai me ligar dia 29"), nunca antes.
- Valores de gráfico inventados = avisar a usuária que são ilustrativos.

## Zooms

`Zooms([(t0, t1, escala, foco_y | 'top', tipo)])`: `'punch'` (corte seco, reação/frase forte),
`'smooth'` (entra/sai em 0.3s), `'slow'` (cresce durante o trecho). `'top'` ancora no topo e
DESCE a pessoa (abre espaço para card acima da cabeça).

## Fluxo de trabalho

1. **Baixar do Drive** (pasta com subpastas Vídeo 1..N, `roteiro` (print), referências, PDF da marca):
   listar com o conector do Google Drive (`search_files` com `parentId = '<id>'`) e baixar cada arquivo com
   `curl -L -o src/vN.mov "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`.
   Ler os roteiros (imagens) — "Tela:"/"Texto na tela" indica o que destacar.
2. **Ambiente** (uma vez por máquina): `bash scripts/setup.sh` — instala faster-whisper, onnxruntime
   e as fontes (via npm fontsource, pois o GitHub é bloqueado) em `~/.fonts`.
   Pastas do projeto (definir `EDIT_ROOT` ou rodar a partir dela): `src/ wav/ sfx/ out/`.
3. **Efeitos**: `python3 scripts/sfx.py && python3 scripts/sfx2.py` (o segundo gera click/key/count finais).
4. **Transcrever**: extrair `wav/vN.wav` (mono 16k) e `python3 scripts/transcribe.py medium 1 2 3`
   → `wav/vN.json` (palavras com tempo). Corrigir erros com `fix_words` (ex.: "Digos"→"Divos",
   "desfoto"→"discuto"; checar contas — "um terço" era 1/12).
5. **Mapear o rosto**: tirar 1 quadro por vídeo com grade de y para saber onde ficam cabeça/boca.
6. **Escrever `vN.py`** copiando a estrutura de `exemplos/` (Combo, BlackCard, Sprite/Dynamic,
   Zooms, lista S de SFX, `Subtitles(words, bloqueios)`).
   **Cuidado com `find()`**: sempre passe `after` quando a palavra se repete
   (ex.: "quatro coisas" no gancho × "Quatro," no tópico; "agora" aparece 2 vezes).
7. **Preview** de um trecho: `python3 vN.py 15 18` → `out/preview_vN.mp4`.
8. **Render** completo: `python3 vN.py` (1080×1920, 30fps, H.264 CRF 17, AAC 192k).
9. **Conferir**: `python3 scripts/check.py out/X.mp4 out/c.jpg 1 4.5 9 ...` e OLHAR a imagem:
   grade, rosto livre, textos legíveis, nada cortado pela cabeça.
10. **Entregar** os MP4 e listar o que precisa de confirmação dela (valores ilustrativos,
    correções de transcrição, quem fala cada fala em trends).

## Trend / POV com perguntas em off

Pergunta da voz de fundo → caixinha (`question_box_img`) no topo com **só um clique** ao aparecer;
a reação da pessoa fica SEM legenda (expressão) com zoom lento/punch. Elementos de apoio
(calendário, calculadora) do lado oposto ao que ela segura o celular.
