"""Builds server/sonuc.html, the closing report, from public/mesai-81-mesai.csv."""
import csv, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(root / "public/mesai-81-mesai.csv", encoding="utf-8-sig")))
cash = [int(r["kasa"]) for r in rows]
pay = [int(r["bordro"]) for r in rows]
assert len(rows) == 81 and cash[-1] == -15431 and sum(pay) == 176425
contrib = sum(int(r["pilot geliri"]) + int(r["bakım geliri"]) - int(r["deney gideri"]) for r in rows)
assert contrib == 100211
tr = lambda n: f"{n:,}".replace(",", ".").replace("-", "−")

def chart(vals, lo, hi, ticks, W, H, fs, marks, cls, label, ref=None, color="#c9e77f"):
    l, r, t, b = fs * 4.6, fs * 1.2, fs * 2.2, fs * 2.2
    x = lambda d: l + (d - 1) / 80 * (W - l - r)
    y = lambda v: t + (hi - v) / (hi - lo) * (H - t - b)
    o = [f'<svg class="{cls}" viewBox="0 0 {W} {H}" role="img" aria-label="{label}" font-size="{fs}">']
    for v in ticks:
        o.append(f'<line x1="{l}" x2="{W-r}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{"#77766f" if v==0 else "#26282d"}"/><text x="{l-fs*.6}" y="{y(v)+fs*.35:.1f}" text-anchor="end" fill="#a3a198">{tr(v)}</text>')
    for d in (1, 20, 40, 60, 81):
        o.append(f'<text x="{x(d):.1f}" y="{H-fs*.5}" text-anchor="middle" fill="#a3a198">{d}</text>')
    if ref:
        v, text = ref
        o.append(f'<line x1="{l}" x2="{W-r}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#e0b651" stroke-width="2" stroke-dasharray="6 5"/><text x="{W-r}" y="{y(v)+fs*1.4:.1f}" text-anchor="end" fill="#e0b651">{text}</text>')
    o.append(f'<polyline fill="none" stroke="{color}" stroke-width="2.5" stroke-linejoin="round" points="{" ".join(f"{x(i+1):.1f},{y(v):.1f}" for i, v in enumerate(vals))}"/>')
    for d, text, dy, anchor in marks:
        o.append(f'<circle cx="{x(d):.1f}" cy="{y(vals[d-1]):.1f}" r="5" fill="{color}" stroke="#0a0b0e" stroke-width="2"/><text x="{x(d):.1f}" y="{y(vals[d-1])+dy*fs:.1f}" text-anchor="{anchor}" fill="#efece3" font-weight="600">{text}</text>')
    return "".join(o) + "</svg>"

def both(vals, lo, hi, ticks, marks, label, ref=None, color="#c9e77f"):
    return chart(vals, lo, hi, ticks, 920, 360, 14, marks, "wide", label, ref, color) + chart(vals, lo, hi, ticks, 380, 300, 12, marks, "narrow", label, ref, color)

g1 = both(cash, -20000, 50000, [-20000, 0, 20000, 40000],
    [(31, "Zirve 43.109", -1, "middle"), (62, "İlk kredi", -1.1, "middle"), (81, "−15.431", 1.7, "end")],
    "Kasa 31. mesaide 43.109 TL ile zirve yaptı, 73. mesaide eksiye düştü, 81. mesaide eksi 15.431 TL oldu.")
g2 = both(pay, 0, 5000, [0, 1000, 2000, 3000, 4000],
    [(1, "1.030", -1, "start"), (81, "4.111", -1, "end")],
    "Mesai başına bordro 1.030 TL'den başladı, 81. mesaide 4.111 TL oldu. İşlerin günlük ortalama kazancı 1.237 TL.",
    (1237, "İşlerin kazandırdığı: ortalama 1.237"), "#f7aa87")
html = (root / "tools/sonuc.template.html").read_text()
assert "{{KASA}}" in html and "{{BORDRO}}" in html
html = html.replace("{{KASA}}", g1).replace("{{BORDRO}}", g2)
assert "—" not in html and not set("âîûÂÎÛ") & set(html)
(root / "server/sonuc.html").write_text(html)
