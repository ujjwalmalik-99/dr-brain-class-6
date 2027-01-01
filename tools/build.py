"""Checks words.txt and makes the small files that the app reads.

    python tools/build.py          checks and writes live/ (GitHub does the same after every change, see .github/workflows)
    python tools/build.py --check  only checks

Nothing is written when one check fails: the app then keeps the last good state. Only Python itself is needed.
"""
import hashlib, json, os, random, re, shutil, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, "live"); OLD = os.path.join(ROOT, "old")
KINDS = "thing idea doing how small number time colour".split()
TOPIC = 16      # so many words lie in one folder of live/
faults = []
sys.stdout.reconfigure(encoding="utf-8")
def fault(t): faults.append(t)
def sha(t): return hashlib.sha256(t.encode("utf-8")).hexdigest()[:10]
def small(o): return json.dumps(o, ensure_ascii=False, separators=(",", ":"))
def lines(name):
    try:
        with open(os.path.join(ROOT, name), encoding="utf-8-sig") as f: return [(i, l.strip()) for i, l in enumerate(f, 1) if l.strip() and not l.startswith("#")]
    except OSError: fault(f"{name}: is missing"); return []
    except UnicodeDecodeError: fault(f"{name}: is not saved as UTF-8"); return []
def made(new):
    """The list with the time when it was made. Is nothing else new, the old time stays. A list that is older than the one inside of the app never takes its place."""
    rest = lambda o: {k: v for k, v in o.items() if k != "made"}
    for d in (OUT, OLD):
        try:
            with open(os.path.join(d, "index.json"), encoding="utf-8") as f: old = json.load(f)
            if rest(old) == rest(new): return old
        except (OSError, ValueError): pass
    return {**new, "made": int(time.time())}

def words():
    out, seen = [], {}
    for i, l in lines("words.txt"):
        p = [x.strip() for x in l.split("|")]; at = f"words.txt, line {i}"
        if len(p) != 3: fault(f"{at}: must be word | meaning | kind"); continue
        w, m, k = p
        if not re.fullmatch(r"[A-Za-z][A-Za-z' -]{0,23}", w): fault(f"{at}: \"{w}\" is no English word of at most 24 letters")
        if not re.fullmatch(r"[\u0900-\u097f][\u0900-\u097f -]{0,39}", m): fault(f"{at}: the meaning \"{m}\" must be Hindi letters, at most 40")
        if k not in KINDS: fault(f"{at}: the kind \"{k}\" is not known. Known are: {', '.join(KINDS)}")
        if w.lower() in seen: fault(f"{at}: \"{w}\" stands in line {seen[w.lower()]} already")
        seen[w.lower()] = i; out.append((w, m, k))
    if not faults and len(out) < 50: fault("words.txt: at least 50 words are needed")
    return out

# small words of a meaning that say nothing about it
EMPTY = set("करना करने किया करके होना होने हुआ हुई हुए वाला वाली वाले वालों का की के को से में पर ने और या न ना जो कि है हो एक देना लेना जाना रहना रखना आना बनाना लगाना दिखाना पाना कर दे ले जा रहा किसी कोई अपना अपनी अपने तरह चीज़ बात काम हिस्सा जगह आदमी इंसान लोग दिन समय साल मौसम बहुत कम".split())
def core(m): t = set(re.split(r"[ -]", m)); return (t - EMPTY) or t

def build():
    l = words(); near = {}
    for i, x in lines("near.txt"):
        a, _, b = x.partition(":"); near.setdefault(a.strip().lower(), set()).update(y.strip().lower() for y in b.split(","))
    try: grade, state = (lambda o: (o["class"], o["state"]))(json.load(open(os.path.join(ROOT, "class.json"), encoding="utf-8")))
    except (OSError, ValueError, KeyError): fault("class.json: must hold \"class\" and \"state\""); grade, state = 0, ""
    if faults: return None
    cores = [core(m) for _, m, _ in l]
    def apart(i, j): a, b = l[i][0].lower(), l[j][0].lower(); return i != j and b not in near.get(a, ()) and a not in near.get(b, ()) and not cores[i] & cores[j] and l[i][1] != l[j][1]
    def wrong(i, dice, used):
        """Three words of the same kind that mean something else, mostly out of the neighbourhood, about as long as the right answer."""
        for same, far in ((True, 150), (True, len(l)), (False, 150)):
            pool = [j for j in range(max(0, i - far), min(len(l), i + far)) if (not same or l[j][2] == l[i][2]) and j not in used and apart(i, j)]; dice.shuffle(pool)
            pool = sorted(pool[:14], key=lambda j: abs(len(l[j][1]) - len(l[i][1]))); out = []
            for j in pool:
                if all(apart(j, k) for k in out): out.append(j)
                if len(out) == 3: used.update(out); return out
        used.clear(); return wrong(i, dice, used)
    topics, files = [], {}
    for n in range(0, len(l), TOPIC):
        parts = []
        for i in range(n, min(n + TOPIC, len(l))):
            w, m, _ = l[i]; dice = random.Random(w); used = set(); q = []
            for k, back in enumerate((False, True, False, True, False), 1):
                j = wrong(i, dice, used); a, b = (1, 0) if not back else (0, 1)
                q.append({"n": k, "ask": [{"do": ["इंग्लिश का शब्द चुनो", "Choose the English word"] if back else ["इसका मतलब चुनो", "Choose the meaning"]}, 500, {"big": m if back else w}], "yes": l[i][a], "no": [l[x][a] for x in j]})
            parts.append({"learn": [{"do": ["नया शब्द", "New word"]}, 400, {"big": w}, 500, {"mean": m}], "more": [{"big": w}, 400, {"mean": m}], "q": q})
        h = sha("".join(small(p) for p in parts)); t = len(topics) + 1; topics.append([f"Words {n + 1} to {n + len(parts)}", f"शब्द {n + 1} से {n + len(parts)}", 5 * len(parts), h, len(parts)])
        for k, p in enumerate(parts, 1): files[f"words/{t:03d}/{k:02d}.json"] = small({"of": h, **p})
    subject = {"id": "words", "title": "Word Meaning", "icon": "book", "colour": "0F9476", "kind": "points", "hindi": "शब्दों के अर्थ", "about": "Words you need every day", "art": "book", "series": f"words{grade}", "points": topics}
    index = made({"v": 2, "class": grade, "made": 0, "state": state, "subjects": [subject], "files": {}}); t = small(index)
    files["index.json"] = t; files["check.json"] = small({"v": 2, "class": grade, "made": index["made"], "state": state, "sum": sha(t), "subjects": 1, "points": len(topics), "questions": 5 * len(l)})
    print(f"Class {grade}: {len(l)} words, {5 * len(l)} questions"); return files

def main():
    files = build()
    if faults:
        for x in faults: print("FAULT", x)
        print(len(faults), "faults. Nothing was written."); sys.exit(1)
    if "--check" in sys.argv: print("Everything is right."); return
    shutil.rmtree(OUT, ignore_errors=True)
    for p, d in files.items():
        f = os.path.join(OUT, p); os.makedirs(os.path.dirname(f), exist_ok=True)
        with open(f, "w", encoding="utf-8", newline="\n") as o: o.write(d)
    print("live/ is written.")
main()
