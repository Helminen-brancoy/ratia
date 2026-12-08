#!/usr/bin/env python3
"""Ratia-pakan datadiat: year.html (vuosi kuvaajana), target.html (tavoite) ja appendix.html (liite).

Käyttö:
    python3 gen_charts.py <data.json> <slides-kansio>

data.json-esimerkki on tiedostossa assets/data_2026-11.json (marraskuun 2026 raportti).
Kopioi se työkansioon, päivitä luvut ja tekstit ja aja skripti. Skripti ei keksi lukuja:
kaikki arvot tulevat data.jsonista, ja se vain laskee summat, MER:t ja palkkien korkeudet.

Listat ovat 13 kuukauden mittaisia (sama kuukausi vuotta aiemmin -> raporttikuukausi).
targets on raporttivuoden 12 kuukausitavoitetta.
"""
import json
import sys

NB = " "  # sitova välilyönti: tuhaterotin ja luvun ja yksikön väli
LOGO = "project/ds/brancoydesignsystem_f69b7d/assets/logo/brancoy-lockup-black.png"


def fi(x, d=0):
    """Suomalainen luku: 12 345,6 (tuhaterotin sitova välilyönti)."""
    return f"{x:,.{d}f}".replace(",", NB).replace(".", ",")


def foot(page):
    return (f'<div class="foot"><p class="fa">↳</p><div class="fl"><img class="flogo" src="{LOGO}" '
            f'alt="Brancoy"></div><p class="fp">{page}</p></div>')


def meta(num, name, right):
    return (f'<div class="meta">\n<p class="mn">{num}</p>\n<p class="ms">{name}</p>\n'
            f'<p class="mc">{right}</p>\n</div>')


def h2(main, grey=None):
    if grey:
        return f'<h2 class="h">{main} <span class="g">{grey}</span></h2>'
    return f'<h2 class="h">{main}</h2>'


def year_slide(D):
    Y = D["year"]
    os_, b2b, oth, mk = D["os"], D["b2b"], D["oth"], D["mk"]
    labels = D["months_short"]
    n = len(labels)
    tot = [a + b + c for a, b, c in zip(os_, b2b, oth)]
    H, MKH = 250, 64
    mx, mkmx = max(tot), max(mk)
    last = n - 1
    cols = []
    for i in range(n):
        ho = round(os_[i] / mx * H)
        hb = max(2, round(b2b[i] / mx * H))
        cls = " yvb" if i == last else ""
        cols.append(f'<div class="ycol"><p class="yv{cls}">{fi(tot[i] / 1000)}</p>'
                    f'<div class="yb2" style="height:{hb}px"></div>'
                    f'<div class="yb1" style="height:{ho}px"></div></div>')
    mrow = "".join(f'<p class="ym{" ymb" if i == last else ""}">{m}</p>' for i, m in enumerate(labels))
    mkrow = "".join(f'<div class="ycol ycols"><p class="yv">{fi(v / 1000, 1)}</p>'
                    f'<div class="yb3" style="height:{max(2, round(v / mkmx * MKH))}px"></div></div>' for v in mk)
    merrow = "".join(f'<p class="ymer{" ymb" if i == last else ""}">{fi(o / k, 1)}</p>'
                     for i, (o, k) in enumerate(zip(os_, mk)))
    note = f'<p class="lt ln">{Y["legend_note"]}</p>' if Y.get("legend_note") else ""
    return f'''<section id="year" class="tight" data-transition="fade">
{meta(Y["section"], "Vuosi kuvaajana", D["client"] + " · " + D["months_long"][0] + "–" + D["months_long"][-1])}
{h2(Y["h2"], Y.get("h2_grey"))}
<div class="leg"><div class="lk lk1"></div><p class="lt">Verkkokauppa</p><div class="lk lk2"></div><p class="lt">B2B</p><div class="lk lk3"></div><p class="lt">Mainoskulut (Meta + Google)</p>{note}</div>
<div class="ygrid">
<p class="yl">Myynti yhteensä, k€</p>
{"".join(cols)}
<p class="yl"></p>
{mrow}
<p class="yl">Mainoskulut, k€</p>
{mkrow}
<p class="yl">MER</p>
{merrow}
</div>
<div class="spacer"></div>
<p class="src">{Y["src"]}</p>
{foot(Y["page"])}
</section>
'''


def target_slide(D):
    T = D["target"]
    tgt = T["targets"]
    k = T["report_month_index"]           # raporttikuukausi 0 = tammi … 11 = joulu
    act = D["os"][len(D["os"]) - (k + 1):]  # raporttivuoden toteumat tammikuusta raporttikuuhun
    names = ["Tammi", "Helmi", "Maalis", "Huhti", "Touko", "Kesä", "Heinä", "Elo", "Syys", "Loka", "Marras", "Joulu"]
    TH = 240
    tmx = max(max(act), max(tgt))
    cols = []
    for i in range(12):
        ht = round(tgt[i] / tmx * TH)
        if i <= k:
            ha = round(act[i] / tmx * TH)
            cls = " yvb" if i == k else ""
            cols.append(f'<div class="tcol"><p class="yv{cls}">{fi(act[i] / 1000)}</p><div class="tpair">'
                        f'<div class="tt" style="height:{ht}px"></div><div class="ta" style="height:{ha}px"></div></div></div>')
        else:
            cols.append(f'<div class="tcol"><p class="yv yvm">{fi(tgt[i] / 1000)}</p><div class="tpair">'
                        f'<div class="tt" style="height:{ht}px"></div><div class="ta" style="height:0px"></div></div></div>')
    mrow = "".join(f'<p class="ym{" ymb" if i == k else ""}">{m}</p>' for i, m in enumerate(names))
    kp = "\n".join(f'<div class="kpi">\n<p class="kl">{l}</p>\n<p class="kv">{v}</p>\n<p class="kd">{d}</p>\n</div>'
                   for l, v, d in T["kpis"])
    cum, tcum = sum(act), sum(tgt[:k + 1])
    print(f"tavoite: toteuma {cum:.2f} / tavoite {tcum:.2f} = {cum / tcum * 100:.1f} %, ero {cum - tcum:+.2f}, "
          f"ennuste {cum + sum(tgt[k + 1:]):.2f}", file=sys.stderr)
    return f'''<section id="target" class="tight" data-transition="fade">
{meta(T["section"], "Tavoite " + str(T["year"]), D["client"] + " · " + T["range_label"])}
{h2(T["h2"], T.get("h2_grey"))}
<div class="leg"><div class="lk lkt"></div><p class="lt">Tavoite</p><div class="lk lk1"></div><p class="lt">Toteuma, verkkokauppa (k€)</p></div>
<div class="tgrid">
{"".join(cols)}
{mrow}
</div>
<div class="spacer"></div>
<div class="kpis k3">
{kp}
</div>
<p class="src">{T["src"]}</p>
{foot(T["page"])}
</section>
'''


def appendix_slide(D):
    A = D["appendix"]
    M = D["months_long"]
    n = len(M)
    vis, ses, chk, ords, aov = D["visitors"], D["sessions"], D["checkouts"], D["orders"], D["aov_b2c"]
    os_, b2b, oth, mk = D["os"], D["b2b"], D["oth"], D["mk"]
    tot = [a + b + c for a, b, c in zip(os_, b2b, oth)]
    rows = []
    for i in range(n):
        last = i == n - 1
        cls = ' class="hl"' if last else ""
        b0, b1 = ("<b>", "</b>") if last else ("", "")
        cells = [fi(vis[i]), fi(ses[i]), fi(chk[i] / ses[i] * 100, 2) + NB + "%", fi(ords[i]), fi(aov[i], 2) + NB + "€",
                 fi(os_[i]) + NB + "€", fi(b2b[i]) + NB + "€", fi(tot[i]) + NB + "€", fi(mk[i]) + NB + "€", fi(os_[i] / mk[i], 1)]
        rows.append(f'<tr{cls}><td class="tn">{b0}{M[i]}{b1}</td>' + "".join(f"<td>{b0}{c}{b1}</td>" for c in cells) + "</tr>")
    r = range(n - A["ytd_months"], n)  # raporttivuoden kuukaudet
    s = lambda L: sum(L[i] for i in r)
    sos, smk = s(os_), s(mk)
    totrow = (f'<tr class="tot"><td class="tn">{A["ytd_label"]}</td>' + "".join(f"<td>{c}</td>" for c in [
        fi(s(vis)), fi(s(ses)), fi(s(chk) / s(ses) * 100, 2) + NB + "%", fi(s(ords)), "–", fi(sos) + NB + "€",
        fi(s(b2b)) + NB + "€", fi(s(tot)) + NB + "€", fi(smk) + NB + "€", fi(sos / smk, 1)]) + "</tr>")
    return f'''<section id="appendix" class="tight" data-transition="fade">
{meta(A["section"], "Liite", D["client"] + " · Kasvuexcel " + M[0] + "–" + M[-1])}
<h2 class="h">Kuukausiluvut 13 kuukaudelta</h2>
<table class="tbl mtbl">
<tr><th class="tn" style="width:10%">Kuukausi</th><th style="width:8%">Kävijät</th><th style="width:8%">Istunnot</th><th style="width:8%">Konversio</th><th style="width:8%">Tilaukset</th><th style="width:9%">KA (B2C)</th><th style="width:11%">Verkkokauppa</th><th style="width:10%">B2B</th><th style="width:11%">Yhteensä</th><th style="width:10%">Mainoskulut</th><th style="width:7%">MER</th></tr>
{"".join(rows)}
{totrow}
</table>
<div class="spacer"></div>
<p class="src">{A["src"]}</p>
{foot(A["page"])}
</section>
'''


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    D = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2].rstrip("/")
    lists = ["os", "b2b", "oth", "mk", "visitors", "sessions", "checkouts", "orders", "aov_b2c", "months_long", "months_short"]
    lens = {k: len(D[k]) for k in lists}
    if len(set(lens.values())) != 1:
        sys.exit(f"listojen pituudet eroavat: {lens}")
    for name, fn in (("year", year_slide), ("target", target_slide), ("appendix", appendix_slide)):
        open(f"{out}/{name}.html", "w", encoding="utf-8").write(fn(D))
        print(f"kirjoitettu {out}/{name}.html", file=sys.stderr)


if __name__ == "__main__":
    main()
