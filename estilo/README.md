# Estilo de edição — Be.Dent (Instagram Reels)

Padrão tirado da edição da própria Ketlen (vídeo 2, "Vídeo editado") e usado em todos os vídeos.

## Corte
- Sem pausas: cortar todo silêncio e respiração entre e dentro das frases (fala "corrida").
- Usar sempre a última tomada certa de cada frase; tirar erros, repetições e falas de bastidor.
- Zoom em todo corte, alternando zoom in (efeito `swish`) e zoom out (`swish_rev`).

## Cor
- `cor_bedent.cube`: LUT tirado da edição dela (filtros do CapCut). Aplicar no quadro inteiro,
  com vinheta leve (`vignette=angle=PI/4.5` no ffmpeg).

## Textos (sempre dentro da margem do Instagram: x 88–995, y 262–1459 em 1080x1920)
| Elemento | Fonte | Cor | Onde |
|---|---|---|---|
| Legenda que acompanha a fala (1 palavra por vez) | Poppins Bold, ~44 px | branco | altura das mãos (y ≈ 1195) |
| Título (monta palavra por palavra, com `ref_click`) | Inter SemiBold ~88 px, letras bem juntas; 2ª linha na mesma fonte, linhas coladas | branco | centralizado na altura do peito (y ≈ 930), nunca no rosto; some ~0,5 s depois da palavra |
| Destaque "amarelinho" (escreve na tela, com `chalk`) | La Belle Aurore com traço engrossado | amarelo-creme `#F1E092` | altura das mãos; é escrita **enquanto ela fala a palavra** e some logo depois (~0,25 s) |

A fonte original do destaque é a **MrSmith** do CapCut, que é paga e não está disponível para download aqui.
A La Belle Aurore é a gratuita mais parecida. Se o arquivo .ttf/.otf da MrSmith for colocado no Drive,
ela passa a ser usada no lugar.

## Efeitos sonoros (pedido da Ketlen)
- Legenda branca de baixo: **sem** efeito sonoro.
- Título / palavra importante: zoom rápido no rosto + **`ref_click.wav`** (o clique tirado da edição dela).
  O título fica **no peito**, sem cobrir o rosto, e a legenda de baixo some enquanto ele aparece.
- Letra amarela: às vezes o som de escrita (`chalk.wav`), baixinho.

## Final
- Só fechar a tela até o preto com **`ref_close.wav`** (som tirado da edição dela). **Sem logo.**

## Exportação
- 4K (2160x3840), 30 fps, HEVC (`hvc1`), ~17 Mbps, áudio AAC 256k, volume −14 LUFS
  (mesmo formato da gravação do iPhone 14 Pro).

As fontes desta pasta são do Google Fonts, sob a SIL Open Font License (arquivos `OFL-*.txt`).

## Tipos de legenda acrescentados (dez/2026)

| Tipo | Como é | Quando usar | Som |
|---|---|---|---|
| **Combinação** (`combos`) | Linha branca grossa (Poppins Bold 64) + linha amarela manuscrita logo abaixo (La Belle Aurore), escrita em sincronia com a fala | Frase-chave que merece as duas tipografias juntas | clique na branca + giz na amarela |
| **Palavra a palavra** (`pops`) | Palavras em caixa alta, brancas, Montserrat ExtraBold 80, empilhadas, uma de cada vez | Listas curtas de sintomas / sinais | um clique por palavra |

Outras opções do `compose_v2.py`:
- `"fade_out": false` — termina o vídeo normal, sem escurecer. Usar quando dois vídeos do mesmo lote terminariam igual.
- `"smooth": [t1, t2]` — conserta corte seco deixado na edição do cliente: troca os quadros em volta do corte por uma dissolvência curta, sem mudar a duração nem o áudio.
- `hands` aceita um 4º item com o nº de palavras faladas a que a escrita amarela se sincroniza, quando o texto exibido tem mais palavras que o falado.

### Vídeo institucional com fotos (`bin/natal2.py`)
Fotos da clínica em tela cheia (recorte 9:16, leve push-in), tratadas para a paleta dela (um pouco menos saturadas, mais quentes), com escurecimento de baixo para o texto ler. Texto em creme + palavra-chave em dourado manuscrito. Uma cena em cartão sobre o fundo creme para foto horizontal, e fecho tipográfico Be Dent / ODONTOLOGIA. Renderizado em 1080x1920, porque as fotos de origem não têm resolução para 4K.

### Institucional com clipes e sem voz (`bin/natal3.py`)
Versão aprovada do vídeo de fim de ano: seis clipes da Dra. Gabi tirados dos brutos (momentos em que ela não está falando, achados por nível de áudio adaptativo), 4,1 s cada, com o LUT de cor de cada ambiente, sem áudio original.

- Um título por clipe, no estilo de legenda dela: bloco branco grosso (Poppins Bold 62) com a última palavra em amarelo manuscrito (La Belle Aurore 96) **na mesma linha**, escrita da esquerda para a direita. `/` no texto força quebra de linha.
- Bloco centralizado em y = 0,595 da altura — na altura do peito, longe do rosto.
- Clima de Natal sem apelação: luz dourada desfocada (bokeh) em movimento lento, leve aquecimento e vinheta, e uma batidinha de brilho a cada corte.
- Música original escrita no próprio script: sinos de celesta sobre pad quente em Fá, com guizo suave marcando o tempo.

#### Como escolher os trechos (v4)
Os clipes não são escolhidos no olho: `bin/smilescan.py` passa o detector de expressão facial (MediaPipe FaceLandmarker) pelo bruto inteiro a 3 quadros por segundo e grava o quanto ela está sorrindo em cada instante. Depois é só procurar a janela de 4,1 s com sorriso alto do início ao fim (e boca fechada, sem desvio de cabeça) em cada bruto. Resolve de vez o "ela está com cara de triste".

#### Olheiras
`soften_circles()` no `natal3.py`: acha os dois olhos por landmark, monta uma elipse suave logo abaixo de cada um e **clareia só o que está mais escuro que a pele em volta** (`lift = blur - original`, só o positivo). A textura da pele, os cílios e as marquinhas ficam todos; some só a sombra. Força 0,62 — dá para subir ou descer sem perder naturalidade. As posições são suavizadas no tempo (média móvel) para não tremer.

#### Música e clique
A trilha do v4 é mais animada: glockenspiel sobre C–G–Am–F a 112 BPM, guizo nas colcheias, baixo pontuando e pad quente. O clique dela (`ref_click.wav`, -13 dB) entra em cada palavra amarela.
