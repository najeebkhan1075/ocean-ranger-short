# Ocean Ranger picture/sound timeline. DUR is the measured
# voice.wav duration; every beat is anchored to words.json (sentence-by-sentence
# estimated timings) and sentences.json (exact sentence starts).
import json
import os
import wave

FPS = 30
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
VOICE = os.path.join(ROOT, "voice", "voice.wav")


def _voice_dur():
    with wave.open(VOICE, "rb") as w:
        return w.getnframes() / w.getframerate()


DUR = _voice_dur()                       # 67.599 s (measured)
TOTAL = int(round(DUR * FPS))
fr = lambda f: f / FPS

WORDS = json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def word_start(word, occurrence=0):
    """start time of the n-th occurrence of a word in words.json"""
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["start"])


def word_end(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["end"])


# sentence starts (exact, from sentences.json) -- the reliable anchors
SENT = {0: 0.0, 1: 5.013, 2: 10.896, 3: 15.571, 4: 20.191, 5: 24.446, 6: 28.729, 7: 32.646, 8: 38.277, 9: 40.482, 10: 43.670, 11: 46.156, 12: 49.232, 13: 54.329}

# ---- anchors from the narration (words.json / sentences.json) ----
# Legacy names kept so music.py / sfx.py / mix.py need no structural changes.
HOOK_END = SENT[1]                       # setting: Grand Banks
SETTING_END = SENT[3]                    # storm on Valentine's Day
HOOP = SENT[4]
SLIP = SENT[4]                           # aboard: passengers, crew, archives
BURST_SENT = 20.807                     # wave "smashed" the porthole
BURST = 20.807
NOWARN = SENT[5]
BLAST = SENT[7]                          # after midnight, lifeboats
WALL = SENT[7] + 1.5
GALLONS = 37.273                         # "capsized" (quiet)
WAVE = SENT[7]                           # freezing seas defeat rescue
TEA = SENT[10]                           # bathtub toy
WAKE = SENT[12]
SNAP = 20.807                            # porthole impact
DIED2 = SENT[12]
LUCKILY = SENT[8]
UNLUCKY = SENT[9]
VAT = SENT[10]
HOOPS = SENT[10]
STRAIN = SENT[9]                         # controls fail, water pulls it over
BALLOON = SENT[10]                       # bathtub-toy analogy
POP = SENT[11]                           # fill one float, toy rolls
AFTER = SENT[12]                         # Royal Commission / stronger rules
CENTURY = SENT[13]
THEATRE = SENT[13]                       # St John's memorial
STILL = SENT[13]                         # memorial
END = DUR

# music dropout: silent from the porthole smash through the capsize,
# returning at "Luckily" (deadpan double line).
QUAKE = BURST_SENT
DROPOUT_START = QUAKE
RETURN = LUCKILY
CRASH = SNAP
BOWL_ANALOGY = BALLOON
LAKE = THEATRE

# music sections (name, start, end) — also the mix level-automation sections.
# "action" is the 2 s build into the burst (snare roll into the dead stop);
# the burst itself is the dropout.
SECTIONS = [
    ("hook", 0.0, HOOK_END),
    ("setting", HOOK_END, SETTING_END),
    ("action", SETTING_END, QUAKE),
    ("dropout", QUAKE, RETURN),
    ("return", RETURN, BOWL_ANALOGY),
    ("bowl", BOWL_ANALOGY, AFTER),
    ("consequence", AFTER, LAKE),
    ("callback", LAKE, DUR),
]


def words(path):
    return json.load(open(path, encoding="utf-8"))
