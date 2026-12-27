"""Musik zu den Aufführungen: hier selbst gesetzt und gerendert, keine fremde Aufnahme. Nur gemeinfreie Komponisten
(Tschaikowski gest. 1893, Mussorgski gest. 1881): Die Themen sind frei für Oboe, Harfe und Streicher gesetzt, keine Ausgabe wird nachgestochen.

    python -X utf8 werkzeuge/bolschoi/musik.py        → module/bolshoi_zal/klang/<stück>.ogg   (nahtlose Schleife)
"""
import os, re, subprocess, sys
import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, "..", "..", "module", "bolshoi_zal", "klang")
SR = 44100
HALB = {n: i for i, n in enumerate("C C# D D# E F F# G G# A A# B".split())} | {"Bb": 10, "Eb": 3, "Ab": 8, "Gb": 6, "Db": 1}
midi = lambda n: (lambda m: HALB[m[1]] + 12 * (int(m[2]) + 1))(re.match(r"([A-G][#b]?)(\d)", n))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

def huell(n, an, aus):
    h = np.ones(n); a, r = min(n, int(an * SR)), min(n, int(aus * SR))
    h[:a] *= np.linspace(0, 1, a); h[-r:] *= np.linspace(1, 0, r) ** 1.5
    return h
def holz(f, d, teil):                            # Oboe / Flöte: Obertöne + Vibrato
    n = int((d + .15) * SR); t = np.arange(n) / SR
    ph = 2*np.pi*f*t + .012*f*.33*np.sin(2*np.pi*5.2*t) * np.clip((t - .2) / .35, 0, 1)
    return sum(a * np.sin((k + 1) * ph) for k, a in enumerate(teil)) * huell(n, .07, .16)
oboe = lambda f, d: holz(f, d, (.45, .5, .32, .12, .08, .04))
floete = lambda f, d: holz(f, d, (.85, .16, .05))
def streicher(f, d):
    n = int((d + .5) * SR); t = np.arange(n) / SR
    w = sum(np.sin(2*np.pi*f*c*k*t + 9*c*k) / k**1.9 for c in (.9972, 1, 1.0031) for k in range(1, 6))
    return .2 * w * huell(n, .35, .5)
def harfe(f, d):
    t = np.arange(int(1.7 * SR)) / SR
    return sum(np.sin(2*np.pi*f*k*t) * np.exp(-(2.2 + 1.9*k)*t) / k**1.5 for k in range(1, 6)) * huell(len(t), .003, .3)
def celesta(f, d):
    t = np.arange(int(1.4 * SR)) / SR
    return (np.sin(2*np.pi*f*t) + .35*np.sin(2*np.pi*2*f*t)*np.exp(-4*t) + .12*np.sin(2*np.pi*4.02*f*t)*np.exp(-9*t)) * np.exp(-3.4*t) * huell(len(t), .002, .2)
def glocke(f, d):
    t = np.arange(int((d + 1.6) * SR)) / SR
    return sum(a * np.sin(2*np.pi*f*r*t) * np.exp(-k*t) for r, a, k in ((.5, .5, .5), (1, 1, .9), (1.19, .45, 1.3), (1.5, .3, 1.7), (2, .35, 2.2), (2.74, .18, 3.5))) * huell(len(t), .004, .4)
def blech(f, d):
    n = int((d + .2) * SR); t = np.arange(n) / SR
    return sum(np.sin(2*np.pi*f*k*t + .2*k) / k**1.25 * (1 - np.exp(-t * (30 / k))) for k in range(1, 9)) * .5 * huell(n, .04, .18)
def bass(f, d):
    t = np.arange(int((d + .2) * SR)) / SR
    return (np.sin(2*np.pi*f*t) + .3*np.sin(4*np.pi*f*t)) * np.exp(-.7*t) * huell(len(t), .02, .2)

# Melodie je Takt „Schlag:Note:Dauer“; Harmonie je Takt (Grundton, Terz, Quinte)
STUECKE = {
    "ozero": dict(tempo=74,
        harmonie="B3,D4,F#4|B3,D4,F#4|G3,B3,D4|B3,D4,F#4|B3,D4,F#4|D4,F#4,A4|F#3,A#3,C#4|B3,D4,F#4",
        melodie="""0:F#5:2 2:B4:.5 2.5:C#5:.5 3:D5:.5 3.5:E5:.5|0:F#5:1.5 1.5:D5:.5 2:F#5:1.5 3.5:D5:.5
0:F#5:1.5 1.5:B4:.5 2:D5:.5 2.5:B4:.5 3:G4:.5 3.5:D5:.5|0:B4:3
0:F#5:2 2:B4:.5 2.5:C#5:.5 3:D5:.5 3.5:E5:.5|0:F#5:1 1:G5:1 2:A5:1.5 3.5:G5:.5
0:F#5:1.5 1.5:E5:.5 2:C#5:1 3:A#4:1|0:B4:3.5"""),
    # Nussknacker: Tanz der Zuckerfee (e-Moll), Celesta über leisem Zupfen
    "nuss": dict(tempo=92, schlaege=2, stimmen=("celesta", "celesta"), lage=(0, 0), begl="zupf", mit=False,
        harmonie="E3,G3,B3|E3,G3,B3|B2,D#3,F#3|E3,G3,B3|E3,G3,B3|A2,C3,E3|B2,D#3,F#3|E3,G3,B3",
        melodie="""0:G5:.25 .5:E5:.25 1:G5:.5 1.5:F#5:.5|0:D#5:.5 .5:E5:.5 1:D5:.25 1.25:D5:.25 1.5:D5:.5
0:C#5:.25 .25:C#5:.25 .5:C#5:.5 1:C5:.25 1.25:C5:.25 1.5:C5:.5|0:B4:.25 .5:E5:.25 1:C5:.25 1.5:E5:.25
0:B4:.5 .5:G5:.25 1:E5:.25 1.5:G5:.5|0:F#5:.5 .5:C5:.5 1:B4:.25 1.25:B4:.25 1.5:B4:.5
0:A#4:.25 .25:A#4:.25 .5:A#4:.5 1:A4:.25 1.25:A4:.25 1.5:A4:.5|0:G4:.5 1:E5:.5"""),
    # Boris Godunow: Krönungsszene – zwei Glockenakkorde im Tritonusabstand, darüber das Blech
    "boris": dict(tempo=52, stimmen=("blech", "blech"), lage=(0, 0), begl="glocken", mit=False,
        harmonie="Ab2,C4,Eb4,Gb4|D3,C4,D4,F#4|Ab2,C4,Eb4,Gb4|D3,C4,D4,F#4|C3,C4,E4,G4|G2,B3,D4,G4|C3,C4,E4,G4|C3,C4,E4,G4",
        melodie="0:Eb5:4|0:D5:4|0:Eb5:2 2:Gb5:2|0:F#5:4|0:G5:2 2:E5:2|0:D5:2 2:G5:2|0:C5:2 2:E5:2|0:G5:4"),
    # Bilder einer Ausstellung: „Promenade“, abwechselnd fünf und sechs Schläge; erst Trompete, dann volle Streicher
    "kartinki": dict(tempo=92, takte=(5, 6, 5, 6), stimmen=("blech", "floete"), lage=(0, 0), begl="akkorde", mit=True,
        harmonie="Bb2,D4,F4|F3,A3,C4|Bb2,D4,F4|Eb3,G3,Bb3",
        melodie="0:G4:1 1:F4:1 2:Bb4:1 3:C5:.5 3.5:F5:.5 4:D5:1|0:C5:.5 .5:F5:.5 1:D5:1 2:Bb4:1 3:C5:1 4:G4:1 5:F4:1|0:D5:1 1:Eb5:1 2:C5:1 3:F5:.5 3.5:Bb5:.5 4:G5:1|0:F5:.5 .5:D5:.5 1:Eb5:1 2:C5:1 3:D5:1 4:Bb4:2"),
}

def baue(st):
    s = 60 / st["tempo"]; ev = []
    akk = [[midi(x) for x in t.split(",")] for t in st["harmonie"].split("|")]
    mel = [t.split() for t in st["melodie"].replace("\n", "|").split("|")]
    assert len(akk) == len(mel)
    lang = st.get("takte") or (st.get("schlaege", 4),) * len(akk)
    begl = st.get("begl", "harfe"); t0 = 0.0
    for durchgang in range(2):
        stimme, lage = st.get("stimmen", ("oboe", "floete"))[durchgang], st.get("lage", (0, 0))[durchgang]
        for a, m, n4 in zip(akk, mel, lang):
            for e in m:
                b, nn, d = e.split(":")
                ev.append((stimme, t0 + float(b)*s, float(d)*s, midi(nn) + lage))
                if durchgang and st.get("mit", True): ev.append(("streicher", t0 + float(b)*s, float(d)*s, midi(nn) - 12))
            if begl == "harfe":
                ev.append(("bass", t0, n4*s, a[0] - 12))
                for n in a: ev.append(("streicher", t0, n4*s, n))
                lauf = [a[0], a[1], a[2], a[0] + 12, a[1] + 12, a[2] + 12, a[0] + 12, a[2]]
                for j, n in enumerate(lauf): ev.append(("harfe", t0 + j*s/2, s/2, n))
            elif begl == "zupf":
                for j in range(n4 * 2):
                    for n in ([a[0] - 12] if j % 2 == 0 else a[1:]): ev.append(("harfe", t0 + j*s/2, s/2, n + (12 if j % 2 else 0)))
            elif begl == "glocken":
                ev.append(("bass", t0, n4*s, a[0]))
                for n in a: ev.append(("streicher", t0, n4*s, n))
                for j in range(n4): ev.append(("glocke", t0 + j*s, s, a[j % len(a)] + (12 if j % 2 else 0)))
                ev.append(("glocke", t0, n4*s, a[0]))
            else:
                for j in range(n4):
                    ev.append(("bass", t0 + j*s, s, a[0] - (0 if j % 2 == 0 else -7)))
                    if durchgang:
                        for n in a[1:]: ev.append(("streicher", t0 + j*s, s, n))
            t0 += n4 * s
    return ev, t0

INSTR = dict(oboe=(oboe, .3, .05), floete=(floete, .3, .15), streicher=(streicher, .13, -.3), harfe=(harfe, .17, .45), bass=(bass, .2, 0),
             celesta=(celesta, .34, .1), glocke=(glocke, .12, -.2), blech=(blech, .26, .2))

def rendere(name, st):
    ev, dauer = baue(st)
    n = int(dauer * SR); L, R = np.zeros(n), np.zeros(n)
    for instr, t0, d, m in ev:
        f, pegel, pan = INSTR[instr]
        w = f(hz(m), d) * pegel
        i = (int(t0 * SR) + np.arange(len(w))) % n              # Ausklang am Ende läuft in den Anfang
        np.add.at(L, i, w * (1 - pan) / 2); np.add.at(R, i, w * (1 + pan) / 2)
    for x in (L, R):                                             # etwas Saal: drei Echos, zyklisch
        roh = x.copy()
        for ms, g in ((97, .22), (173, .16), (291, .11)): x += g * np.roll(roh, int(ms / 1000 * SR))
    m = max(np.abs(L).max(), np.abs(R).max())
    pcm = (np.stack([L, R], 1) / m * .85 * 32767).astype("<i2").tobytes()
    os.makedirs(ZIEL, exist_ok=True)
    aus = os.path.join(ZIEL, name + ".ogg")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "libvorbis", "-q:a", "3", aus], input=pcm, check=True)
    print(f"{name}: {dauer:.1f} s, {os.path.getsize(aus)//1024} KB")

if __name__ == "__main__":
    for name, st in STUECKE.items():
        if len(sys.argv) < 2 or name in sys.argv[1:]: rendere(name, st)
