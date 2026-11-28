"""Trilha de Natal suave (caixinha de música) — 'Noite Feliz' (Stille Nacht, 1818, domínio público).
Gerada aqui, sem direitos autorais de gravação. Uso: python3 musica_natal.py saida.wav"""
import numpy as np, wave, sys
SR = 44100
N = {'C4': 261.63, 'D4': 293.66, 'E4': 329.63, 'F4': 349.23, 'G4': 392.0, 'A4': 440.0, 'B4': 493.88,
     'C5': 523.25, 'D5': 587.33, 'E5': 659.25, 'F5': 698.46, 'G3': 196.0, 'C3': 130.81, 'F3': 174.61, 'G2': 98.0}
mel = [('G4', 1.5), ('A4', .5), ('G4', 1), ('E4', 3), ('G4', 1.5), ('A4', .5), ('G4', 1), ('E4', 3),
       ('D5', 2), ('D5', 1), ('B4', 3), ('C5', 2), ('C5', 1), ('G4', 3),
       ('A4', 2), ('A4', 1), ('C5', 1.5), ('B4', .5), ('A4', 1), ('G4', 1.5), ('A4', .5), ('G4', 1), ('E4', 3),
       ('A4', 2), ('A4', 1), ('C5', 1.5), ('B4', .5), ('A4', 1), ('G4', 1.5), ('A4', .5), ('G4', 1), ('E4', 3),
       ('D5', 2), ('D5', 1), ('F5', 1.5), ('D5', .5), ('B4', 1), ('C5', 3), ('E5', 3),
       ('C5', 1.5), ('G4', .5), ('E4', 1), ('G4', 1.5), ('F4', .5), ('D4', 1), ('C4', 6)]
# baixo: um acorde por compasso (3 tempos)
bass = ['C3', 'C3', 'C3', 'C3', 'G2', 'G2', 'C3', 'C3', 'F3', 'F3', 'C3', 'C3', 'F3', 'F3', 'C3', 'C3',
        'G2', 'G2', 'C3', 'C3', 'C3', 'G2', 'C3', 'C3']
BPM = 66; beat = 60 / BPM
total = sum(d for _, d in mel) * beat + 2
out = np.zeros(int(SR * total))


def tone(f, dur, amp, bright=1.0):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 2.2) * (1 - np.exp(-t * 300))
    x = np.sin(2 * np.pi * f * t) + 0.35 * bright * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 4) \
        + 0.12 * bright * np.sin(2 * np.pi * 3.01 * f * t) * np.exp(-t * 7)
    return x * env * amp


pos = 0.0
for n, d in mel:
    s = int(pos * SR); x = tone(N[n], d * beat + 1.2, 0.5)
    out[s:s + len(x)] += x[:len(out) - s]; pos += d * beat
for k, b in enumerate(bass):
    s = int(k * 3 * beat * SR); x = tone(N[b], 3 * beat + 0.8, 0.22, bright=0.4)
    out[s:s + len(x)] += x[:len(out) - s]
# brilho de sininho discreto no início de cada frase
for k in range(0, 24, 4):
    s = int(k * 3 * beat * SR); t = np.arange(int(SR * 1.2)) / SR
    x = (np.sin(2 * np.pi * 2093 * t) + 0.5 * np.sin(2 * np.pi * 3136 * t)) * np.exp(-t * 5) * 0.08
    out[s:s + len(x)] += x[:len(out) - s]
# eco leve (sala)
d1 = int(0.23 * SR); out[d1:] += 0.25 * out[:-d1]
out = out / np.max(np.abs(out)) * 0.8
st = np.stack([out, np.roll(out, 300)], 1)
with wave.open(sys.argv[1] if len(sys.argv) > 1 else 'musica_natal.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print(round(total, 1), 's')
