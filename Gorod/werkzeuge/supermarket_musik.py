"""Kaufhausmusik für den Supermarkt: komponiert und gerendert von hier, keine fremde Aufnahme, keine fremde Melodie.

    python -X utf8 werkzeuge/supermarket_musik.py        → module/supermarket/klang/musik.ogg

Zwei Stücke hintereinander, als nahtlose Schleife (was am Ende ausklingt, liegt am Anfang noch einmal darunter):
eine Bossa nova in C (Vibrafon, dann Flöte) und ein leichter Swing in F (Flöte, Glockenspiel). Am Ende klingt alles
wie aus kleinen Deckenlautsprechern. Melodien: „Schlag:Note:Dauer“ je Takt, Schläge ab 0.
"""
import os, re, subprocess, sys
import numpy as np

SR = 44100
rng = np.random.default_rng(7)
HALB = {n: i for i, n in enumerate("C C# D D# E F F# G G# A A# B".split())} | {"Db": 1, "Eb": 3, "Gb": 6, "Ab": 8, "Bb": 10}
ART = {"maj7": (0, 4, 7, 11), "m7": (0, 3, 7, 10), "7": (0, 4, 7, 10), "m6": (0, 3, 7, 9), "6": (0, 4, 7, 9), "dim": (0, 3, 6, 9)}
midi = lambda n: (lambda m: HALB[m[1]] + 12 * (int(m[2]) + 1))(re.match(r"([A-G][#b]?)(\d)", n))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

def akkord(name):
    m = re.match(r"([A-G][#b]?)(.*)", name)
    return HALB[m[1]], ART[m[2]]

BOSSA = dict(tempo=126, swing=0.5, art="bossa", teile=[
    ("vibra", "Cmaj7 Cmaj7 Em7 A7 Dm7 G7 Cmaj7 G7", """0:E5:1.5 1.5:G5:.5 2:B5:1.5|0:A5:.5 .5:G5:2.5|0:G5:1 1.5:F#5:.5 2:D5:1.5|0:C#5:2.5 3:E5:.5
0:F5:1.5 1.5:A5:.5 2:C6:1.5|0:B5:.5 .5:A5:1 2:F5:1.5|0:E5:3|2:D5:.5 2.5:D#5:.5 3:D5:.5"""),
    ("vibra", "Cmaj7 Cmaj7 Gm7 C7 Fmaj7 Fm6 Em7,A7 Dm7,G7", """0:E5:1.5 1.5:G5:.5 2:B5:1.5|0:D6:.5 .5:B5:2.5|0:Bb5:1.5 1.5:A5:.5 2:F5:1.5|0:E5:1 1.5:G5:.5 2:Bb5:1.5
0:A5:2 2.5:C6:.5 3:A5:.5|0:Ab5:2 2.5:F5:.5 3:D5:.5|0:G5:1.5 2:E5:.5 2.5:C#5:1|0:D5:1.5 2:F5:.5 2.5:B4:1"""),
    ("floete", "Fmaj7 Fmaj7 Em7 Em7 Dm7 G7 Cmaj7 C7", """0:C6:2.5 3:A5:.5|0:G5:.5 .5:A5:2|0:B5:2.5 3:G5:.5|0:F#5:.5 .5:G5:2
0:A5:1.5 1.5:F5:.5 2:D5:1.5|0:E5:.5 .5:F5:1 2:B5:1.5|0:G5:3|1:E5:.5 1.5:G5:.5 2:Bb5:1.5"""),
    ("floete", "Fmaj7 Fm6 Em7 A7 Dm7 Dm7 G7 G7", """0:A5:1.5 1.5:C6:.5 2:E6:1.5|0:D6:2 2.5:C6:.5 3:Ab5:.5|0:B5:2.5 3:D6:.5|0:C#6:1 1.5:B5:.5 2:G5:1.5
0:A5:3|0:F5:.5 1:A5:.5 2:C6:1.5|0:B5:3|1:G5:.5 1.5:A5:.5 2:B5:.5 2.5:D6:1"""),
    ("vibra", "Cmaj7 Cmaj7 Em7 A7 Dm7 G7 Cmaj7 G7", """0:E5:1.5 1.5:G5:.5 2:B5:1.5|0:A5:.5 .5:G5:2.5|0:G5:1 1.5:B5:.5 2:D6:1.5|0:C#6:2.5 3:A5:.5
0:C6:1.5 1.5:A5:.5 2:F5:1.5|0:G5:.5 .5:A5:1 2:B5:1.5|0:C6:.5 .5:G5:2.5|2:B5:.5 2.5:A5:.5 3:F5:.5"""),
    ("vibra", "Cmaj7 Cmaj7 Gm7 C7 Fmaj7 Fm6 Dm7,G7 C6", """0:E5:1.5 1.5:G5:.5 2:B5:1.5|0:D6:.5 .5:B5:2.5|0:Bb5:1.5 1.5:A5:.5 2:F5:1.5|0:E5:1 1.5:G5:.5 2:Bb5:1.5
0:A5:2 2.5:C6:.5 3:E6:.5|0:D6:2 2.5:C6:.5 3:Ab5:.5|0:A5:1 1.5:F5:.5 2:D5:.5 2.5:B4:1|0:C5:.5 1:G5:.5 1.5:C6:2"""),
])
SWING = dict(tempo=118, swing=0.64, art="swing", teile=[
    ("floete", "F6 Dm7 Gm7 C7 F6 Dm7 Gm7 C7", """0:C5:.5 .5:F5:.5 1:A5:1.5 3:G5:.5|0:F5:1.5 2:D5:1|0:Bb5:.5 .5:A5:.5 1:G5:1.5 3:F5:.5|0:E5:2.5
0:C5:.5 .5:F5:.5 1:A5:1.5 3:C6:.5|0:D6:1.5 2:A5:1|0:Bb5:1 1:D6:.5 2:G5:1|0:E5:1 1.5:G5:.5 2:C5:1"""),
    ("glocke", "F6 F7 Bbmaj7 Bbm6 Am7 D7 Gm7,C7 F6", """0:C6:1 1:A5:.5 2:F5:1|0:Eb6:1 1:C6:.5 2:A5:1|0:D6:1.5 2:F5:.5 2.5:A5:.5 3:Bb5:.5|0:Db6:1.5 2:Bb5:.5 2.5:G5:1
0:C6:2 3:A5:.5|0:A5:.5 .5:F#5:.5 1:C6:1.5|0:Bb5:1 1:G5:.5 2:E5:.5 2.5:G5:1|0:F5:2"""),
    ("floete", "Bbmaj7 Bbm6 Am7 D7 Gm7 C7 F6 C7", """0:D6:2 2.5:C6:.5 3:A5:.5|0:Bb5:.5 .5:Db6:2|0:C6:2 2.5:G5:.5 3:E5:.5|0:F#5:1 1:A5:.5 2:C6:1
0:Bb5:1.5 2:G5:.5 2.5:D5:1|0:E5:1 1:G5:.5 2:Bb5:1|0:A5:2.5|1:G5:.5 1.5:A5:.5 2:Bb5:.5 2.5:G5:.5 3:E5:.5"""),
    ("glocke", "F6 Dm7 Gm7 C7 F6 D7 Gm7,C7 F6", """0:C5:.5 .5:F5:.5 1:A5:1.5 3:G5:.5|0:F5:1.5 2:D5:1|0:Bb5:.5 .5:A5:.5 1:G5:1.5 3:F5:.5|0:E5:2.5
0:C6:.5 .5:A5:.5 1:F5:1.5 3:A5:.5|0:C6:1.5 2:F#5:1|0:G5:.5 .5:Bb5:.5 1:D6:.5 2:C6:.5 2.5:E5:1|0:F5:.5 1:C6:.5 2:F6:1.5"""),
])

# ---------------------------------------------------------------- Instrumente: (Frequenz, Dauer in s, Lautstärke) → Mono
def huell(n, an, aus):
    h = np.ones(n); a, r = min(n, int(an * SR)), min(n, int(aus * SR))
    h[:a] *= np.linspace(0, 1, a); h[-r:] *= np.linspace(1, 0, r) ** 1.5
    return h
def vibra(f, d):
    t = np.arange(int(min(3.2, d + 1.6) * SR)) / SR
    w = np.sin(2*np.pi*f*t) * np.exp(-1.5*t) + .22*np.sin(2*np.pi*4*f*t) * np.exp(-7*t) + .06*np.sin(2*np.pi*10*f*t) * np.exp(-22*t)
    return w * (1 + .22*np.sin(2*np.pi*5.2*t)) * huell(len(t), .002, .3)
def glocke(f, d):
    t = np.arange(int(1.8 * SR)) / SR
    return .75 * (np.sin(2*np.pi*f*t)*np.exp(-2.6*t) + .3*np.sin(2*np.pi*2.76*f*t)*np.exp(-6*t) + .1*np.sin(2*np.pi*5.4*f*t)*np.exp(-13*t)) * huell(len(t), .001, .3)
def floete(f, d):
    n = int((d + .12) * SR); t = np.arange(n) / SR
    ph = 2*np.pi*f*t + 5.0/5.3*.012*f*.35*np.sin(2*np.pi*5.3*t) * np.clip((t-.18)/.3, 0, 1)
    hauch = np.convolve(rng.normal(size=n), np.ones(6)/6, "same") * .03
    return (.8*np.sin(ph) + .2*np.sin(2*ph) + .07*np.sin(3*ph) + hauch) * huell(n, .05, .12) * (1 + .05*np.sin(2*np.pi*5.3*t))
def gitarre(f, d):
    t = np.arange(int((d + .5) * SR)) / SR
    w = sum(np.sin(2*np.pi*f*k*t + k) * np.exp(-(3.2 + 1.7*k)*t) / k**1.3 for k in range(1, 7) if f*k < 9000)
    return .5 * w * huell(len(t), .003, .25)
def bass(f, d):
    t = np.arange(int((d + .15) * SR)) / SR
    return (np.sin(2*np.pi*f*t) + .35*np.sin(4*np.pi*f*t)*np.exp(-5*t) + .15*np.sin(6*np.pi*f*t)*np.exp(-9*t)) * np.exp(-1.3*t) * huell(len(t), .006, .12)
def streicher(f, d):
    n = int((d + .5) * SR); t = np.arange(n) / SR
    w = sum(np.sin(2*np.pi*f*c*k*t + 9*c*k) / k**1.9 for c in (.9972, 1, 1.0031) for k in range(1, 6))
    return .2 * w * huell(n, .45, .5)
def shaker(f, d):
    n = int(.07 * SR); r = np.diff(rng.normal(size=n + 1)); return .35 * r * huell(n, .018, .05)
def besen(f, d):
    n = int(.2 * SR); return .3 * np.diff(rng.normal(size=n + 1)) * np.exp(-np.arange(n)/SR*22) * huell(n, .004, .05)
def rim(f, d):
    t = np.arange(int(.06 * SR)) / SR; return (np.sin(2*np.pi*1750*t) + .6*np.sin(2*np.pi*2630*t)) * np.exp(-85*t)
INSTR = dict(vibra=vibra, glocke=glocke, floete=floete, gitarre=gitarre, bass=bass, streicher=streicher, shaker=shaker, besen=besen, rim=rim)
MISCH = dict(vibra=(.34, -.15), glocke=(.36, .2), floete=(.29, .1), gitarre=(.25, .4), bass=(.25, 0), streicher=(.12, -.3), shaker=(.2, .5), besen=(.24, -.4), rim=(.12, -.5))

def stimmlage(grund, toene, unten=55):          # enge Lage ab g, damit die Akkorde kaum springen
    return sorted(unten + (grund + x - unten) % 12 for x in toene)

def noten(stueck, takt0):
    """→ [(Instrument, Beginn in s, Dauer, midi, Anschlag)], Taktzahl"""
    s = 60 / stueck["tempo"]; ereignisse = []; takt = 0; warn = []
    def zeit(tk, b):
        g = int(b); r = b - g
        return takt0 + (tk*4 + g + (stueck["swing"] if abs(r - .5) < .01 else r)) * s
    for instr, folge, melodie in stueck["teile"]:
        akk = [[akkord(x) for x in t.split(",")] for t in folge.split()]
        mel = [t.split() for t in melodie.replace("\n", "|").split("|")]
        assert len(akk) == len(mel) == 8, (folge, len(akk), len(mel))
        for i, (ak, me) in enumerate(zip(akk, mel)):
            tk = takt + i
            for e in me:
                b, nn, d = e.split(":"); b, d = float(b), float(d); m = midi(nn)
                g, tt = ak[-1 if len(ak) > 1 and b >= 2 else 0]
                iv = (m - g) % 12
                # lange Töne: Akkordton oder None/Sexte (große None 2, Sexte 9; kleine None nie)
                if d >= 1 and iv not in {x for x in tt} | {2, 9}: warn.append((tk, e, folge.split()[i]))
                ereignisse.append((instr, zeit(tk, b), d * s, m, rng.uniform(.85, 1)))
            grund = lambda j: ak[-1 if len(ak) > 1 and j else 0]
            for j in (0, 1):
                g, tt = grund(j); m = 36 + (g - 4) % 12 + 4 - 0; m = m if m >= 40 else m + 12
                quint = m + (tt[2] if m + tt[2] <= 52 else tt[2] - 12)
                if stueck["art"] == "bossa":
                    ereignisse += [("bass", zeit(tk, 2*j), 1.4*s, m if j == 0 or len(ak) > 1 else quint, 1), ("bass", zeit(tk, 2*j + 1.5), .45*s, quint if j == 0 or len(ak) > 1 else m, .7)]
                else:
                    ereignisse += [("bass", zeit(tk, 2*j), .9*s, m, 1), ("bass", zeit(tk, 2*j + 1), .9*s, quint if j == 0 else m + tt[1], .8)]
            schlaege = ((0, 1.5, 3) if tk % 2 == 0 else (.5, 2, 3.5)) if stueck["art"] == "bossa" else (1, 3)
            for b in schlaege:
                g, tt = grund(b >= 2)
                for v, m in enumerate(stimmlage(g, tt)): ereignisse.append(("gitarre", zeit(tk, b) + v*.006, .5*s, m, rng.uniform(.75, 1)))
            for j in range(len(ak)):
                g, tt = ak[j]
                for m in stimmlage(g, tt[1:], 62): ereignisse.append(("streicher", zeit(tk, 2*j), 4*s/len(ak), m, 1))
            if stueck["art"] == "bossa":
                for a in range(8): ereignisse.append(("shaker", zeit(tk, a/2), .1, 60, 1 if a % 2 else .55))
                for b in ((0, 1.5, 3) if tk % 2 == 0 else (1, 2.5)): ereignisse.append(("rim", zeit(tk, b), .1, 60, .9))
            else:
                for b in (0, 1, 1.5, 2, 3, 3.5): ereignisse.append(("besen", zeit(tk, b), .1, 60, 1 if b in (1, 3) else .5))
        takt += 8
    return ereignisse, takt * 4 * s, warn

def filt(x, tief, hoch):                        # sanftes Bandfilter über die ganze Schleife (zyklisch → keine Naht)
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR)
    return np.fft.irfft(F / np.sqrt(1 + (tief/np.maximum(f, 1e-3))**4) / np.sqrt(1 + (f/hoch)**6), len(x))

if __name__ == "__main__":
    a, la, wa = noten(BOSSA, 0); b, lb, wb = noten(SWING, la + 1.2)
    for w in wa + wb: print("Reibung:", w)
    n = int((la + 1.2 + lb + 1.2) * SR); L, R = np.zeros(n), np.zeros(n)
    for instr, t0, d, m, v in a + b:
        w = INSTR[instr](hz(m), d); pegel, pan = MISCH[instr]; w = w * v * pegel
        i = (int(max(0, t0) * SR) + np.arange(len(w))) % n      # Ausklang am Ende läuft in den Anfang
        L[i] += w * np.sqrt((1 - pan)/2); R[i] += w * np.sqrt((1 + pan)/2)
    # Hall einer großen Halle, zyklisch gefaltet
    m = int(1.5 * SR); t = np.arange(m)/SR; out = []
    for k, x in enumerate((L, R)):
        h = np.zeros(n); h[:m] = rng.normal(size=m) * np.exp(-4.6*t) * np.clip(t/.02, 0, 1); h /= np.sqrt((h**2).sum())
        out.append(filt(x + .22 * np.fft.irfft(np.fft.rfft(filt(x, 250, 4000)) * np.fft.rfft(h), n), 130, 7000))
    y = np.stack(out, 1); y *= .1 / np.sqrt((y**2).mean()); y = np.tanh(y * 1.05)     # Effektivwert −20 dB, Spitzen weich
    print(f"{n/SR:.1f} s, Spitze {abs(y).max():.2f}, Naht {abs(y[0]-y[-1]).max():.4f} (üblicher Sprung {np.abs(np.diff(y[:,0])).max():.4f})")
    ziel = os.path.join(os.path.dirname(__file__), "..", "module", "supermarket", "klang", "musik.ogg")
    os.makedirs(os.path.dirname(ziel), exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "libvorbis", "-q:a", "3", ziel], input=y.astype("<f4").tobytes(), check=True)
    print(round(os.path.getsize(ziel)/1024), "KB")
