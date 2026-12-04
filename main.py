import json, os, re, sys
M = {"happy": "yay", "sad": "sorry", "tired": "rest", "anxious": "breathe",
     "angry": "vent", "excited": "woohoo", "lonely": "beside", "bored": "game"}
W = re.compile(r"[^\W_]+")
def ws(s):
    return W.findall(s)
def nm(s):
    return [w for w in ws(s) if w != "I" and w[0].isupper()]
d = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
o = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
if len(sys.argv) > 1:
    i = os.path.basename(sys.argv[1])[:-3]
    with open(sys.argv[1], encoding="utf-8") as h:
        s = h.read()
else:
    try:
        f = sorted(x for x in os.listdir(d) if x.endswith(".in"))[0]
        i = f[:-3]
        with open(os.path.join(d, f), encoding="utf-8") as h:
            s = h.read()
    except Exception:
        i = "out"
        s = sys.stdin.read()
c = json.loads(s)
mw = {w.lower() for w in ws(c["message"]) if len(w) >= 3}
ul = [h[6:] for h in c["history"] if h.startswith("user: ")]
up = [l for l in ul if any(len(w) >= 3 and w.lower() in mw for w in ws(l))]
rc = []
for l in up:
    for n in nm(l):
        if n not in rc:
            rc.append(n)
r = "oh %s, %s!" % (c["name"], M[c["mood"]])
if rc:
    r += " i remember %s," % " and ".join(rc)
r += " i am here for you, always listening."
rem, cur, seen = [], "", set()
for n in nm(c["message"]):
    if n in seen:
        continue
    seen.add(n)
    if cur and len(cur) + 1 + len(n) > 100:
        rem.append(cur)
        cur = n
    else:
        cur = n if not cur else cur + " " + n
if cur:
    rem.append(cur)
out = json.dumps({"reply": r, "remember": rem[:10]}, ensure_ascii=False) + "\n"
try:
    os.makedirs(o, exist_ok=True)
    with open(os.path.join(o, i + ".out"), "w", encoding="utf-8") as h:
        h.write(out)
except OSError:
    sys.stdout.write(out)
