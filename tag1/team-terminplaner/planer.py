from datetime import datetime, timedelta

def parse(s):
    return datetime.strptime(s, "%d.%m.%Y %H:%M")

def ueberschneidet(a, b):
    return a[0] < b[1] and b[0] < a[1]

def freie_slots(termine, start, ende, dauer_min=30):
    termine = sorted(termine)
    slots, t = [], start
    for s, e in termine:
        while t + timedelta(minutes=dauer_min) <= s:
            slots.append(t); t += timedelta(minutes=dauer_min)
        t = max(t, e)
    while t + timedelta(minutes=dauer_min) <= ende:
        slots.append(t); t += timedelta(minutes=dauer_min)
    return slots

def lade(pfad):
    out = []
    for z in open(pfad, encoding="utf-8"):
        z = z.strip()
        if not z or z.startswith("#"): continue
        a, b, *_ = z.split("|")
        out.append((parse(a.strip()), parse(b.strip())))
    return out

if __name__ == "__main__":
    import sys
    t = lade(sys.argv[1] if len(sys.argv) > 1 else "termine.txt")
    for i in range(len(t)):
        for j in range(i + 1, len(t)):
            if ueberschneidet(t[i], t[j]): print("Konflikt:", t[i][0], t[j][0])
    tag = t[0][0].replace(hour=8, minute=0)
    for s in freie_slots(t, tag, tag.replace(hour=17)): print("frei:", s.strftime("%H:%M"))
