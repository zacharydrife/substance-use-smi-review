"""Build the README dashboard graphics in light and dark variants.

    python3 assets/build.py

Design rules:
- TEDS-D figures are read from results/*.csv, never typed in. Literature figures
  are copied from paper.qmd, where each was checked against its source.
- Base styles are the FINAL state; keyframes animate *from* the start state, so
  reduced-motion viewers (animation: none) still see the complete chart.
- Palette matches the profile README (validated for CVD and contrast).
  Psychotic disorders = cyan, bipolar = violet, reference = slate.
- Text uses ink tokens, never data colors.

It also regenerates the README "References" section: pandoc --citeproc renders
every work cited in paper.qmd from references.bib with the paper's own CSL (APA 7)
and splices the result between the <!-- references:start/end --> markers.
"""
import csv
import math
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT.parent / "results"

THEMES = {
    "dark": dict(
        bg0="#070b16", bg1="#0f172a", border="#334155", grid="#1e293b",
        ink="#f8fafc", ink2="#cbd5e1", muted="#94a3b8", faint="#64748b",
        track="#1e293b", gridline="#253247", kicker="#22d3ee",
        cyan="#0891b2", violet="#a855f7", ref="#475569",
        acc=("#22d3ee", "#818cf8", "#c084fc"),
        pill="#0b1220", pill_border="#334155", tile="#0b1220",
    ),
    "light": dict(
        bg0="#ffffff", bg1="#f1f5f9", border="#cbd5e1", grid="#e2e8f0",
        ink="#0f172a", ink2="#334155", muted="#475569", faint="#64748b",
        track="#e2e8f0", gridline="#e2e8f0", kicker="#0e7490",
        cyan="#0891b2", violet="#9333ea", ref="#94a3b8",
        acc=("#0891b2", "#6366f1", "#9333ea"),
        pill="#ffffff", pill_border="#cbd5e1", tile="#ffffff",
    ),
}

SANS = 'ui-sans-serif, -apple-system, &quot;Segoe UI&quot;, Helvetica, Arial, sans-serif'
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
BASE_CSS = f"""
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
    .grow {{ transform-box: fill-box; transform-origin: left center; animation: grow 1.4s cubic-bezier(.2,.7,.2,1) both; }}
    .fade {{ animation: fade .8s ease-out both; }}
    @keyframes grow {{ from {{ transform: scaleX(0); }} }}
    @keyframes fade {{ from {{ opacity: 0; }} }}"""
NO_MOTION = "    @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"
W = 1200

PSY = "Schizophrenia/other psychotic disorders"
BIP = "Bipolar disorders"
OTH = "All other diagnoses"


# ── Data ──────────────────────────────────────────────────────────────────────
def table(name):
    with open(RESULTS / name, newline="") as f:
        return [{k: (float(v) if k not in ("step", "substance", "group", "model", "term", "kind") else v)
                 for k, v in row.items()} for row in csv.DictReader(f)]


SAMPLE = table("sample_sizes.csv")
TA = table("table_a_cooccurrence_by_substance.csv")
TB = {r["group"]: r for r in table("table_b_cannabis_by_diagnosis.csv")}
TC = table("table_c_adjusted_model.csv")
TD = {r["kind"]: r for r in table("table_d_reference_group.csv")}


def model(prefix, term):
    return next(r for r in TC if r["model"].startswith(prefix) and r["term"] == term)


num = lambda x: f"{int(x):,}"
p1 = lambda x: f"{x:.1f}"
p2 = lambda x: f"{x:.2f}"


# ── Shell ─────────────────────────────────────────────────────────────────────
def shell(t, w, h, tid, title, desc, body, css="", rx=18):
    a0, a1, a2 = t["acc"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{tid}-t {tid}-d">
  <title id="{tid}-t">{title}</title>
  <desc id="{tid}-d">{desc}</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg1"]}"/></linearGradient>
    <linearGradient id="acc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a0}"/><stop offset=".5" stop-color="{a1}"/><stop offset="1" stop-color="{a2}"/></linearGradient>
    <clipPath id="clip"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>
  </defs>
  <style>{BASE_CSS}
{css}
{NO_MOTION}
  </style>
  <g clip-path="url(#clip)">
    <rect width="{w}" height="{h}" fill="url(#bg)"/>
{body}
  </g>
  <rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{rx}" fill="none" stroke="{t["border"]}"/>
</svg>
'''


def kicker(t, txt):
    return f'    <rect width="{W}" height="3" fill="url(#acc)"/>\n    <text class="mono" x="56" y="54" font-size="14" fill="{t["kicker"]}">{txt}</text>'


def headline(t, txt, y=88):
    return f'    <text class="sans" x="56" y="{y}" font-size="24" font-weight="700" fill="{t["ink"]}">{txt}</text>'


def source(t, lines, y0):
    return "\n".join(f'    <text class="mono" x="56" y="{y0 + i * 16}" font-size="12" fill="{t["faint"]}">{s}</text>'
                     for i, s in enumerate(lines))


def whisker(t, x_lo, x_hi, yc, delay):
    return (f'    <g class="fade" style="animation-delay:{delay:.2f}s" stroke="{t["ink"]}" stroke-width="2">'
            f'<line x1="{x_lo:.1f}" y1="{yc}" x2="{x_hi:.1f}" y2="{yc}"/>'
            f'<line x1="{x_lo:.1f}" y1="{yc - 7}" x2="{x_lo:.1f}" y2="{yc + 7}"/>'
            f'<line x1="{x_hi:.1f}" y1="{yc - 7}" x2="{x_hi:.1f}" y2="{yc + 7}"/></g>')


# ── Header ────────────────────────────────────────────────────────────────────
def header(t):
    H = 280
    body = f'''    <defs><radialGradient id="glow" cx=".85" cy=".3" r=".5"><stop offset="0" stop-color="#6366f1" stop-opacity=".22"/><stop offset="1" stop-color="#6366f1" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{t["grid"]}"/></pattern></defs>
    <rect width="{W}" height="{H}" fill="url(#grid)" opacity=".7"/>
    <rect width="{W}" height="{H}" fill="url(#glow)"/>
    <rect width="{W}" height="3" fill="url(#acc)"/>
    <text class="mono" x="64" y="70" font-size="15" fill="{t["kicker"]}">~/substance-use-smi-review</text>
    <text class="sans" x="62" y="126" font-size="46" font-weight="700" fill="{t["ink"]}">Substance Use and Serious Mental Illness</text>
    <text class="sans" x="64" y="166" font-size="20" font-weight="600" fill="url(#acc)">A narrative review with descriptive analysis of treatment discharge data</text>
    <text class="sans" x="64" y="206" font-size="16" fill="{t["ink2"]}">Cannabis · schizophrenia spectrum · bipolar disorder · TEDS-D 2022 (SAMHSA)</text>
    <rect x="64" y="226" width="206" height="28" rx="14" fill="none" stroke="{t["border"]}"/>
    <circle cx="82" cy="240" r="4" fill="{t["acc"][2]}"/>
    <text class="mono" x="94" y="245" font-size="12" fill="{t["muted"]}">working paper · draft</text>'''
    return shell(t, W, H, "hdr", "Substance Use and Serious Mental Illness",
                 "A narrative review of substance use, especially cannabis, in schizophrenia spectrum and bipolar disorders, with a descriptive analysis of TEDS-D 2022.",
                 body)


# ── KPI strip ─────────────────────────────────────────────────────────────────
def kpis(t):
    H = 210
    adj = model("adjusted (", PSY)
    tiles = [
        ("episodes analyzed", num(SAMPLE[0]["n"]), "U.S. treatment discharges,", "TEDS-D 2022", t["ref"]),
        ("psychotic disorders", f'{p1(TB[PSY]["pct"])}%', "reported marijuana at admission", f'vs. {p1(TB[OTH]["pct"])}% of all other episodes', t["cyan"]),
        ("adjusted odds ratio", f'{p2(adj["odds_ratio"])}×', "marijuana, psychotic disorders", f'95% CI {p2(adj["ci_lo"])}–{p2(adj["ci_hi"])} · age + sex', t["cyan"]),
        ("registry evidence", "≈ 1 in 4", "induced psychoses later diagnosed", "schizophrenia spectrum", t["acc"][1]),
    ]
    gap, x0 = 20, 24
    tw = (W - 2 * x0 - 3 * gap) / 4
    parts = []
    for i, (lab, big, l1, l2, col) in enumerate(tiles):
        x = x0 + i * (tw + gap)
        d = .15 + i * .15
        parts.append(f'''    <g class="fade" style="animation-delay:{d:.2f}s">
      <rect x="{x:.1f}" y="24" width="{tw:.1f}" height="{H - 48}" rx="14" fill="{t["tile"]}" stroke="{t["border"]}"/>
      <rect x="{x:.1f}" y="24" width="4" height="{H - 48}" rx="2" fill="{col}"/>
      <text class="mono" x="{x + 24:.1f}" y="58" font-size="12" fill="{t["muted"]}">{lab.upper()}</text>
      <text class="sans" x="{x + 22:.1f}" y="112" font-size="40" font-weight="700" fill="{t["ink"]}">{big}</text>
      <text class="sans" x="{x + 24:.1f}" y="144" font-size="14" fill="{t["ink2"]}">{l1}</text>
      <text class="sans" x="{x + 24:.1f}" y="164" font-size="14" fill="{t["muted"]}">{l2}</text>
    </g>''')
    return shell(t, W, H, "kpi", "Key figures",
                 f"{num(SAMPLE[0]['n'])} discharge episodes analyzed; marijuana reported in {p1(TB[PSY]['pct'])}% of psychotic-disorder episodes vs {p1(TB[OTH]['pct'])}% of others; "
                 f"adjusted odds ratio {p2(adj['odds_ratio'])} (95% CI {p2(adj['ci_lo'])}–{p2(adj['ci_hi'])}); about 1 in 4 induced psychoses later diagnosed schizophrenia spectrum.",
                 "\n".join(parts), rx=18)


# ── Sample flow ───────────────────────────────────────────────────────────────
def sample_flow(t):
    H = 352
    rows = [
        ("All discharge records", "starting file", SAMPLE[0]["n"], t["ref"]),
        ("Analysis A · co-occurrence by substance", "valid PSYPROB, six primary substances", SAMPLE[1]["n"], t["acc"][1]),
        ("Analysis B · cannabis by diagnosis", "valid DSMCRIT", SAMPLE[2]["n"], t["cyan"]),
        ("Analysis C · logistic model", "B with valid sex", SAMPLE[3]["n"], t["cyan"]),
        ("Sensitivity · cannabis dx removed", "C without DSMCRIT 7, 10", SAMPLE[4]["n"], t["violet"]),
    ]
    x0, bw, total = 470, 560, SAMPLE[0]["n"]
    p = []
    for i, (lab, sub, n, col) in enumerate(rows):
        y = 84 + i * 44
        p.append(f'    <text class="sans" x="{x0 - 20}" y="{y + 12}" font-size="15" fill="{t["ink2"]}" text-anchor="end">{lab}</text>')
        p.append(f'    <text class="mono" x="{x0 - 20}" y="{y + 29}" font-size="11" fill="{t["faint"]}" text-anchor="end">{sub}</text>')
        p.append(f'    <rect x="{x0}" y="{y}" width="{bw}" height="24" rx="4" fill="{t["track"]}"/>')
        p.append(f'    <rect class="grow" style="animation-delay:{.2 + i * .15:.2f}s" x="{x0}" y="{y}" width="{bw * n / total:.1f}" height="24" rx="4" fill="{col}"/>')
        p.append(f'    <text class="sans fade" style="animation-delay:{1.2 + i * .15:.2f}s" x="{x0 + bw + 14}" y="{y + 17}" font-size="15" font-weight="700" fill="{t["ink"]}">{num(n)}</text>')
        p.append(f'    <text class="mono fade" style="animation-delay:{1.2 + i * .15:.2f}s" x="{W - 40}" y="{y + 17}" font-size="12" fill="{t["muted"]}" text-anchor="end">{100 * n / total:.0f}%</text>')
    body = f'''{kicker(t, "// collection · records used per analysis")}
{chr(10).join(p)}
{source(t, ["unit = treatment episode, not person · records coded -9 (missing) excluded per analysis, not listwise",
            "source: results/sample_sizes.csv · analysis/teds_analysis.R"], 320)}'''
    return shell(t, W, H, "flow", "Records used per analysis",
                 "; ".join(f"{r[0]}: {num(r[2])}" for r in rows) + ".", body)


# ── Literature: transition rates ─────────────────────────────────────────────
def literature(t):
    H = 376
    rows = [  # copied from paper.qmd; each checked against the source abstract
        ("General population", "Ontario · 3 years", 0.1, t["ref"], "0.1%"),
        ("Substance-induced psychosis", "Ontario · 3 years", 18.5, t["cyan"], "18.5%"),
        ("Cannabis-induced psychosis", "Ontario · 3 years", 26.0, t["cyan"], "26.0%"),
        ("Substance-induced psychosis", "Norway · 6 years", 27.6, t["cyan"], "27.6%"),
        ("Substance-induced psychosis → bipolar", "Norway · 6 years", 4.5, t["violet"], "4.5%"),
    ]
    x0, u = 470, 20
    X = lambda v: x0 + v * u
    p = []
    for k in range(0, 31, 5):
        p.append(f'    <line x1="{X(k)}" y1="100" x2="{X(k)}" y2="300" stroke="{t["gridline"]}"/>'
                 f'<text class="sans" x="{X(k)}" y="318" font-size="13" fill="{t["muted"]}" text-anchor="middle">{k}%</text>')
    for i, (lab, sub, v, col, txt) in enumerate(rows):
        y = 106 + i * 38
        p.append(f'    <text class="sans" x="{x0 - 20}" y="{y + 12}" font-size="15" fill="{t["ink2"]}" text-anchor="end">{lab}</text>')
        p.append(f'    <text class="mono" x="{x0 - 20}" y="{y + 27}" font-size="11" fill="{t["faint"]}" text-anchor="end">{sub}</text>')
        p.append(f'    <rect class="grow" style="animation-delay:{.2 + i * .15:.2f}s" x="{x0}" y="{y}" width="{max(v * u, 3):.1f}" height="24" rx="4" fill="{col}"/>')
        p.append(f'    <text class="sans fade" style="animation-delay:{1.2 + i * .15:.2f}s" x="{X(v) + 12:.1f}" y="{y + 17}" font-size="15" font-weight="700" fill="{t["ink"]}">{txt}</text>')
    body = f'''{kicker(t, "// evidence · transition from induced psychosis")}
{headline(t, "Share later diagnosed with a schizophrenia spectrum disorder")}
{chr(10).join(p)}
{source(t, ["sources: Myran et al., 2023, JAMA Psychiatry (Ontario) · Rognli et al., 2023, Am J Psychiatry (Norway)", "cumulative incidence · follow-up length differs by study, so compare within a study, not across"], 344)}'''
    return shell(t, W, H, "lit", "Transition from substance-induced psychosis",
                 "Ontario, 3 years: general population 0.1%, substance-induced psychosis 18.5%, cannabis-induced 26.0%. Norway, 6 years: 27.6% to schizophrenia spectrum, 4.5% to bipolar disorder.",
                 body)


# ── Finding 1: co-occurrence by substance ────────────────────────────────────
def substance(t):
    H = 376
    x0, u = 400, 9
    X = lambda v: x0 + v * u
    p = []
    for k in range(0, 71, 10):
        p.append(f'    <line x1="{X(k)}" y1="104" x2="{X(k)}" y2="314" stroke="{t["gridline"]}"/>'
                 f'<text class="sans" x="{X(k)}" y="332" font-size="13" fill="{t["muted"]}" text-anchor="middle">{k}%</text>')
    for i, r in enumerate(TA):
        y = 110 + i * 34
        mj = r["substance"] == "Marijuana/hashish"
        col = t["violet"] if mj else t["ref"]
        p.append(f'    <text class="sans" x="{x0 - 20}" y="{y + 16}" font-size="15" fill="{t["ink"] if mj else t["ink2"]}" font-weight="{700 if mj else 400}" text-anchor="end">{r["substance"]}</text>')
        p.append(f'    <rect class="grow" style="animation-delay:{.2 + i * .12:.2f}s" x="{x0}" y="{y}" width="{r["pct"] * u:.1f}" height="22" rx="4" fill="{col}"/>')
        p.append(f'    <text class="sans fade" style="animation-delay:{1.2 + i * .12:.2f}s" x="{X(r["ci_hi"]) + 12:.1f}" y="{y + 16}" font-size="14" font-weight="700" fill="{t["ink"]}">{p1(r["pct"])}%</text>')
        p.append(f'    <text class="mono fade" style="animation-delay:{1.2 + i * .12:.2f}s" x="{W - 40}" y="{y + 16}" font-size="12" fill="{t["muted"]}" text-anchor="end">n = {num(r["n"])}</text>')
    lo, hi = min(r["pct"] for r in TA), max(r["pct"] for r in TA)
    body = f'''{kicker(t, "// finding 1 · starting from the substance")}
{headline(t, f"Co-occurring mental disorder, {p1(lo)}–{p1(hi)}% by primary substance: cannabis does not stand out")}
{chr(10).join(p)}
{source(t, ["PSYPROB = any co-occurring mental disorder (yes/no) · Wilson 95% CIs are under 0.4 points at these n · results/table_a"], 362)}'''
    return shell(t, W, H, "sub", "Co-occurring mental disorder by primary substance",
                 "; ".join(f'{r["substance"]} {p1(r["pct"])}%' for r in TA) + ".", body)


# ── Finding 2: cannabis by diagnosis group ───────────────────────────────────
def cannabis(t):
    H = 330
    x0, u = 400, 11
    X = lambda v: x0 + v * u
    rows = [(PSY, "Psychotic disorders", t["cyan"]), (BIP, "Bipolar disorders", t["violet"]), (OTH, "All other diagnoses", t["ref"])]
    p = []
    for k in range(0, 61, 10):
        p.append(f'    <line x1="{X(k)}" y1="110" x2="{X(k)}" y2="268" stroke="{t["gridline"]}"/>'
                 f'<text class="sans" x="{X(k)}" y="286" font-size="13" fill="{t["muted"]}" text-anchor="middle">{k}%</text>')
    for i, (key, lab, col) in enumerate(rows):
        r, y = TB[key], 118 + i * 50
        p.append(f'    <text class="sans" x="{x0 - 20}" y="{y + 14}" font-size="16" fill="{t["ink2"]}" text-anchor="end">{lab}</text>')
        p.append(f'    <text class="mono" x="{x0 - 20}" y="{y + 31}" font-size="11" fill="{t["faint"]}" text-anchor="end">n = {num(r["n"])}</text>')
        p.append(f'    <rect class="grow" style="animation-delay:{.2 + i * .2:.2f}s" x="{x0}" y="{y}" width="{r["pct"] * u:.1f}" height="28" rx="4" fill="{col}"/>')
        p.append(whisker(t, X(r["ci_lo"]), X(r["ci_hi"]), y + 14, 1.4 + i * .2))
        ratio = "" if key == OTH else f'  ·  {p2(r["ratio_vs_other"])}× reference'
        p.append(f'    <text class="sans fade" style="animation-delay:{1.4 + i * .2:.2f}s" x="{X(r["ci_hi"]) + 14:.1f}" y="{y + 20}" font-size="16" font-weight="700" fill="{t["ink"]}">{p1(r["pct"])}%<tspan font-weight="400" fill="{t["muted"]}" font-size="14">{ratio}</tspan></text>')
    body = f'''{kicker(t, "// finding 2 · starting from the diagnosis")}
{headline(t, "Marijuana reported at admission, by recorded diagnosis")}
{chr(10).join(p)}
{source(t, ["MARFLG = marijuana reported as primary, secondary, or tertiary substance · whiskers = Wilson 95% CI · results/table_b"], 314)}'''
    return shell(t, W, H, "can", "Marijuana reported at admission by diagnosis group",
                 "; ".join(f'{lab} {p1(TB[k]["pct"])}% (95% CI {p1(TB[k]["ci_lo"])}–{p1(TB[k]["ci_hi"])})' for k, lab, _ in rows) + ".",
                 body)


# ── Finding 3: forest plot ───────────────────────────────────────────────────
def forest(t):
    H = 400
    x0, x1 = 470, 1080
    lo_v, hi_v = 1, 4
    X = lambda v: x0 + (math.log(v) - math.log(lo_v)) / (math.log(hi_v) - math.log(lo_v)) * (x1 - x0)
    models = [("crude", "Crude"), ("adjusted (", "Adjusted for age group + sex"),
              ("adjusted, cannabis", "Adjusted, cannabis dx removed from reference")]
    p = []
    for k in (1, 1.5, 2, 3, 4):
        p.append(f'    <line x1="{X(k):.1f}" y1="104" x2="{X(k):.1f}" y2="336" stroke="{t["gridline"]}"/>'
                 f'<text class="sans" x="{X(k):.1f}" y="354" font-size="13" fill="{t["muted"]}" text-anchor="middle">{k:g}×</text>')
    p.append(f'    <line x1="{X(1):.1f}" y1="100" x2="{X(1):.1f}" y2="338" stroke="{t["muted"]}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    for i, (prefix, lab) in enumerate(models):
        y = 118 + i * 78
        p.append(f'    <text class="sans" x="{x0 - 24}" y="{y + 22}" font-size="15" fill="{t["ink2"]}" text-anchor="end">{lab}</text>')
        for j, (term, col) in enumerate(((PSY, t["cyan"]), (BIP, t["violet"]))):
            r, yc = model(prefix, term), y + 8 + j * 26
            d = .3 + i * .25 + j * .1
            p.append(whisker(t, X(r["ci_lo"]), X(r["ci_hi"]), yc, d))
            p.append(f'    <rect class="fade" style="animation-delay:{d:.2f}s" x="{X(r["odds_ratio"]) - 7:.1f}" y="{yc - 7}" width="14" height="14" rx="3" fill="{col}"/>')
            p.append(f'    <text class="sans fade" style="animation-delay:{d + .3:.2f}s" x="{X(r["ci_hi"]) + 12:.1f}" y="{yc + 5}" font-size="14" font-weight="700" fill="{t["ink"]}">{p2(r["odds_ratio"])}<tspan font-weight="400" fill="{t["muted"]}"> ({p2(r["ci_lo"])}–{p2(r["ci_hi"])})</tspan></text>')
    legend = (f'    <rect x="760" y="70" width="12" height="12" rx="3" fill="{t["cyan"]}"/><text class="sans" x="780" y="81" font-size="14" fill="{t["ink2"]}">Psychotic disorders</text>'
              f'<rect x="940" y="70" width="12" height="12" rx="3" fill="{t["violet"]}"/><text class="sans" x="960" y="81" font-size="14" fill="{t["ink2"]}">Bipolar disorders</text>')
    body = f'''{kicker(t, "// finding 3 · logistic regression")}
{headline(t, "Odds of marijuana reported, vs. all other diagnoses", 84)}
{legend}
{chr(10).join(p)}
{source(t, ["log scale · whiskers = Wald 95% CI · reference = all other diagnoses · results/table_c"], 384)}'''
    return shell(t, W, H, "or", "Odds ratios for marijuana reported at admission",
                 "; ".join(f'{lab}: psychotic {p2(model(pre, PSY)["odds_ratio"])}, bipolar {p2(model(pre, BIP)["odds_ratio"])}' for pre, lab in models) + ".",
                 body)


# ── Nav pills (the method, as a numbered stepper) ────────────────────────────
NAV = [("narrative", "Narrative", "00"), ("assumptions", "Assumptions", "01"), ("collection", "Collection", "02"),
       ("analysis", "Analysis", "03"), ("findings", "Findings", "04"), ("critique", "Critique", "05"),
       ("conclusion", "Conclusion", "06"), ("references", "References", "07")]


def pill(t, label, n):
    w, h = 44 + int(len(label) * 7.9) + 22, 40
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">
  <defs><linearGradient id="acc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["acc"][0]}"/><stop offset="1" stop-color="{t["acc"][2]}"/></linearGradient></defs>
  <rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="{h / 2 - 1}" fill="{t["pill"]}" stroke="{t["pill_border"]}" stroke-width="1.5"/>
  <text x="20" y="25" font-family="{MONO}" font-size="12" fill="url(#acc)" font-weight="700">{n}</text>
  <text x="44" y="25.5" font-family="{SANS}" font-size="15" font-weight="600" fill="{t["ink"]}">{label}</text>
</svg>
'''


def top_pill(t):
    w, h = 112, 32
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Back to top">
  <rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="{h / 2 - 1}" fill="{t["pill"]}" stroke="{t["pill_border"]}" stroke-width="1.5"/>
  <path d="M18 19 L23 13 L28 19" fill="none" stroke="{t["kicker"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="38" y="21" font-family="{SANS}" font-size="13" font-weight="600" fill="{t["ink2"]}">Back to top</text>
</svg>
'''


# ── README references (generated, never hand-typed) ──────────────────────────
REPO = ROOT.parent
START, END = "<!-- references:start -->", "<!-- references:end -->"


def readme_references():
    """Render the paper's reference list with citeproc and splice it into README.md."""
    pandoc = shutil.which("pandoc")
    if not pandoc:
        raise SystemExit("pandoc not found: install it (or use `quarto pandoc`) to rebuild README references")
    qmd = (REPO / "paper.qmd").read_text()
    front = qmd.split("---", 2)[1]
    bib = re.search(r"^bibliography:\s*(\S+)", front, re.M).group(1)
    csl = re.search(r"^csl:\s*(\S+)", front, re.M).group(1)
    keys = set(re.findall(r"^@\w+\{([^,\s]+),", (REPO / bib).read_text(), re.M))
    cited = sorted(k for k in set(re.findall(r"@([A-Za-z0-9_:-]+)", qmd)) if k in keys)
    doc = "---\nnocite: |\n  " + ", ".join("@" + k for k in cited) + "\n---\n"
    out = subprocess.run([pandoc, "--citeproc", "--bibliography", str(REPO / bib), "--csl", csl,
                          "-f", "markdown", "-t", "gfm-raw_html", "--wrap=none"],
                         input=doc, capture_output=True, text=True, check=True).stdout.strip()
    readme = REPO / "README.md"
    text = readme.read_text()
    i, j = text.index(START), text.index(END)
    readme.write_text(text[:i + len(START)] + "\n\n" + out + "\n\n" + text[j:])
    print("README references:", len(cited), "works")


def main():
    (ROOT / "nav").mkdir(exist_ok=True)
    figs = (("header", header), ("kpis", kpis), ("sample-flow", sample_flow), ("literature", literature),
            ("fig-substance", substance), ("fig-cannabis", cannabis), ("fig-odds", forest))
    for mode, t in THEMES.items():
        for name, fn in figs:
            (ROOT / f"{name}-{mode}.svg").write_text(fn(t))
        for slug, label, n in NAV:
            (ROOT / "nav" / f"{slug}-{mode}.svg").write_text(pill(t, label, n))
        (ROOT / "nav" / f"top-{mode}.svg").write_text(top_pill(t))
    print("built", len(list(ROOT.rglob("*.svg"))), "svgs")
    readme_references()


if __name__ == "__main__":
    main()
