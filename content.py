# TritonExec case study: Genpact CHO, C-suite and board-level search, Europe and US. Used by app.py (Streamlit) and build_preview.py.
INK, CORAL, LILAC, MINT, PALE = "#000000", "#C9A646", "#8C6D1F", "#E6C766", "#141414"
COLS = ["ink", "coral", "lilac", "mint"]
HEX = {"ink": INK, "coral": CORAL, "lilac": LILAC, "mint": MINT}

CSS = f"""
.cs {{ font-family:'Helvetica Neue', Arial, sans-serif; color:#1F1E2E; max-width:1150px; margin:0 auto; }}
.cs p, .cs li {{ line-height:1.6; color:#1F1E2E; }}
.cs .banner {{ background:{INK}; border-radius:14px 14px 0 0; padding:1.9rem 2.2rem 1.6rem; position:relative; overflow:hidden; }}
.cs .stripe {{ height:6px; background:linear-gradient(90deg,#8C6D1F,#E6C766,#8C6D1F); border-radius:0 0 14px 14px; margin-bottom:1.2rem; }}
.cs .tag {{ display:inline-block; background:#7C3AED; color:#FFFFFF; font-weight:800; font-size:0.95rem; letter-spacing:0.06em; text-transform:uppercase; padding:0.35rem 0.8rem; border-radius:6px; }}
.cs .btitle {{ color:#FFFFFF; font-size:2.1rem; font-weight:800; margin:0.8rem 0 0.4rem; line-height:1.2; max-width:680px; }}
.cs .btitle .co {{ color:#C4B5FD; }}
.cs .bsub {{ color:#D6CCF2; font-size:1.05rem; max-width:660px; }}
.cs .by {{ color:#FFFFFF; margin-top:1rem; font-size:0.95rem; }}
.cs .by a {{ color:#C4B5FD; text-decoration:none; font-weight:700; }}
.cs .orbs {{ position:absolute; right:30px; top:26px; width:280px; height:150px; }}
.cs .orb {{ position:absolute; border-radius:50%; }}
.cs .kpis {{ display:grid; grid-template-columns:repeat(4,1fr); gap:0.9rem; margin:0 0 1.2rem; }}
.cs .kpi {{ background:{PALE}; border-top:6px solid {CORAL}; border-radius:8px; padding:0.9rem 1rem; }}
.cs .kpi .v {{ font-size:1.7rem; font-weight:800; color:{INK}; }}
.cs .kpi .l {{ font-size:0.85rem; color:#5A5870; }}
.cs .nav {{ display:flex; flex-wrap:wrap; gap:0.45rem; margin:0 0 1.4rem; }}
.cs .nav a {{ text-decoration:none; font-weight:700; font-size:0.86rem; padding:0.5rem 0.85rem; border-radius:8px; color:#FFFFFF; }}
.cs .c-ink {{ background:{INK}; color:#FFFFFF; }} .cs .c-coral {{ background:{CORAL}; color:#FFFFFF; }}
.cs .c-lilac {{ background:{LILAC}; color:#FFFFFF; }} .cs .c-mint {{ background:{MINT}; color:#FFFFFF; }}
.cs .nav a.c-ink, .cs .nav a.c-coral, .cs .nav a.c-lilac, .cs .nav a.c-mint {{ color:#FFFFFF; }}
.cs .block {{ border:1px solid #E4DCFA; border-radius:12px; overflow:hidden; margin:0 0 1.6rem; background:#FFFFFF; scroll-margin-top:70px; }}
.cs .bh {{ padding:0.7rem 1.1rem; font-weight:800; font-size:1.05rem; color:#FFFFFF; }}
.cs .bh small {{ display:block; font-weight:700; font-size:0.72rem; letter-spacing:0.12em; opacity:0.85; }}
.cs .bb {{ padding:1rem 1.2rem 1.1rem; }}
.cs .cards {{ display:grid; grid-template-columns:repeat(3,1fr); gap:0.8rem; margin:0.4rem 0 0.9rem; }}
.cs .cards.two {{ grid-template-columns:repeat(2,1fr); }}
.cs .cards.four {{ grid-template-columns:repeat(4,1fr); }}
.cs .card {{ background:#FFFFFF; border:1px solid #ECEAF5; border-top:5px solid {LILAC}; border-radius:8px; padding:0.8rem 0.9rem; }}
.cs .card.t-coral {{ border-top-color:{CORAL}; }} .cs .card.t-mint {{ border-top-color:{MINT}; }} .cs .card.t-ink {{ border-top-color:{INK}; }}
.cs .card h4 {{ margin:0 0 0.35rem; font-size:0.98rem; color:{INK}; }}
.cs .card div, .cs .card li {{ font-size:0.9rem; color:#3D3B52; }}
.cs .card ul {{ margin:0; padding-left:1.1rem; }}
.cs table.t {{ width:100%; border-collapse:collapse; margin:0.3rem 0 0.9rem; font-size:0.92rem; }}
.cs table.t th {{ background:{INK}; color:#FFFFFF; text-align:left; padding:0.55rem 0.7rem; }}
.cs table.t td {{ border-bottom:1px solid #EEE; padding:0.55rem 0.7rem; vertical-align:top; color:#1F1E2E; }}
.cs table.t tr:nth-child(even) td {{ background:{PALE}; }}
.cs .note {{ background:#F1EBFF; border-left:5px solid {CORAL}; padding:0.75rem 1rem; border-radius:6px; margin:0.5rem 0 0; color:#3B1A72; }}
.cs .code {{ background:#F7F6FC; border:1px solid #E4DCFA; border-radius:6px; padding:0.6rem 0.8rem; font-family:Menlo,Consolas,monospace; font-size:0.82rem; color:#2A2548; white-space:pre-wrap; margin:0.3rem 0 0.8rem; }}
.cs .lbl {{ font-weight:800; font-size:0.85rem; color:{LILAC}; margin-top:0.4rem; }}
.cs .bars {{ margin:0.4rem 0 0.9rem; }}
.cs .brow {{ display:grid; grid-template-columns:170px 1fr 70px; gap:0.6rem; align-items:center; margin:0.3rem 0; font-size:0.9rem; }}
.cs .btrack {{ background:#ECE6FB; border-radius:6px; height:20px; overflow:hidden; }}
.cs .bfill {{ height:20px; border-radius:6px; background:linear-gradient(90deg,{LILAC},{CORAL}); }}
.cs .flow {{ display:flex; flex-wrap:wrap; gap:0.4rem; align-items:center; margin:0.4rem 0 0.9rem; }}
.cs .step {{ background:{PALE}; border:1px solid #D9CCF8; border-radius:8px; padding:0.45rem 0.7rem; font-weight:700; font-size:0.86rem; color:{INK}; }}
.cs .arr {{ color:{CORAL}; font-weight:800; }}
.cs .pb {{ background:{INK}; border-radius:10px; padding:1rem 1.2rem; color:#FFFFFF; margin:0.3rem 0 0.9rem; }}
.cs .pb b, .cs .pb li, .cs .pb p {{ color:#FFFFFF; }}
.cs .pb a {{ color:#C4B5FD; font-weight:800; text-decoration:none; }}
.cs .footer {{ background:{INK}; color:#D6CCF2; text-align:center; font-size:0.85rem; padding:0.8rem; border-radius:10px; margin-top:0.6rem; }}
.cs .footer a {{ color:#C4B5FD; text-decoration:none; }}
@media (max-width:800px) {{ .cs .kpis, .cs .cards, .cs .cards.four {{ grid-template-columns:repeat(2,1fr); }} .cs .orbs {{ display:none; }} .cs .btitle {{ font-size:1.6rem; }} .cs .brow {{ grid-template-columns:110px 1fr 55px; }} }}
"""


DARK = """
.cs { color:#E5E4E2; }
.cs p, .cs li, .cs div { color:#E5E4E2; }
.cs b, .cs strong { color:#FFFFFF; }
.cs .banner { background:radial-gradient(ellipse at top right,#1A1A1A 0%,#000000 60%); border:1px solid #3B3320; border-bottom:none; }
.cs .tag { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%) !important; color:#1A1200 !important; }
.cs .btitle { color:#FFFFFF; }
.cs .btitle .co { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .bsub { color:#C9C9CC; } .cs .by, .cs .by b { color:#F4F4F6; } .cs .by a { color:#E8C872; }
.cs .stripe { background:linear-gradient(90deg,#AA771C,#FCF6BA,#B38728,#E5E4E2,#C0C0C4,#FBF5B7,#AA771C) !important; height:6px; }
.cs .kpi { background:#0E0E0E; border:1px solid #2A2A2A; border-top:4px solid #BF953F; }
.cs .kpi:nth-child(even) { border-top-color:#C0C0C4; }
.cs .kpi .v { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .kpi:nth-child(even) .v { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .kpi .l { color:#B4B5B9; }
.cs .nav a { color:#111111 !important; font-weight:800; border:none; }
.cs .nav a.c-ink, .cs .nav a.c-lilac { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); }
.cs .nav a.c-coral, .cs .nav a.c-mint { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs .block { background:#0A0A0A; border:1px solid #2B2618; }
.cs .bh, .cs .bh small { color:#111111; }
.cs .bh.c-coral, .cs .bh.c-mint { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs .bh.c-ink, .cs .bh.c-lilac { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); border-bottom:none; }
.cs .card { background:#121212; border:1px solid #2A2A2A; border-top:3px solid #BF953F; }
.cs .card:nth-child(even) { border-top-color:#C0C0C4; }
.cs .card h4 { color:#E8C872; } .cs .card:nth-child(even) h4 { color:#E5E4E2; }
.cs .card div, .cs .card li { color:#D4D4D6; }
.cs table.t thead tr { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs table.t th { background:transparent; color:#1A1200; }
.cs table.t td { color:#E5E4E2; border-bottom:1px solid #26231A; background:#0A0A0A; }
.cs table.t tr:nth-child(even) td { background:#141414; }
.cs .note { background:#141109; border-left:4px solid #BF953F; color:#F3E3B0; }
.cs .code { background:#111111; border:1px solid #3A3A3E; color:#E5E4E2; }
.cs .lbl { color:#C0C0C4; }
.cs .step { background:#141414; border:1px solid #BF953F; color:#F4F4F6; } .cs .arr { color:#E8C872; }
.cs .pb { background:#0E0E0E; border:1px solid #C0C0C4; } .cs .pb a { color:#E8C872; }
.cs .footer { background:#000000; border:1px solid #3B3320; color:#B4B5B9; } .cs .footer a { color:#E8C872; }
.cs .orb { opacity:0.95; }
.cs .btitle .pl { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .card h4 { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .card:nth-child(even) h4 { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .lbl { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stripe { background:linear-gradient(90deg,#AA771C,#FCF6BA,#B38728,#70737A,#FFFFFF,#8D9096,#FBF5B7,#AA771C) !important; }
.cs .kpi:nth-child(even) { border-top-color:#A7A9AE; }
.cs .card:nth-child(even) { border-top-color:#A7A9AE; }
.cs .ctag { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%) !important; color:#111 !important; margin-top:8px; font-size:0.85rem; }
.cs .letter { background:#0D0D0D; border:1px solid #2B2618; border-left:4px solid #BF953F; border-radius:6px; padding:1.1rem 1.3rem; font-family:Georgia,"Times New Roman",serif; font-size:0.95rem; line-height:1.6; color:#E5E4E2; white-space:pre-wrap; margin:0.3rem 0 0.9rem; }
.cs .chartgrid { display:grid; gap:14px; margin:0.6rem 0 1rem; }
.cs .chartgrid.c2 { grid-template-columns:1fr 1fr; } .cs .chartgrid.c1 { grid-template-columns:1fr; }
.cs .chartgrid.c1 svg { max-width:620px; display:block; }
.cs .chart { background:#0E0E0E; border:1px solid #2B2618; border-radius:10px; padding:14px 16px 10px; }
.cs .chart .ct { font-weight:800; font-size:0.98rem; margin-bottom:8px; background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .chart .cs-src { font-size:0.72rem; color:#8D9096; margin-top:6px; }
.cs .stats { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin:0.6rem 0 1rem; }
.cs .stat { background:#0E0E0E; border:1px solid #2A2A2A; border-top:3px solid #BF953F; border-radius:10px; padding:14px; }
.cs .stat:nth-child(even) { border-top-color:#A7A9AE; }
.cs .stat .sv { font-size:2rem; font-weight:900; background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stat:nth-child(even) .sv { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stat .sl { color:#E5E4E2; font-size:0.86rem; margin-top:2px; } .cs .stat .ss { color:#8D9096; font-size:0.7rem; margin-top:6px; }
@media (max-width:800px) { .cs .chartgrid.c2 { grid-template-columns:1fr; } .cs .stats { grid-template-columns:repeat(2,1fr); } }
.cs .orb.og { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%) !important; } .cs .orb.op { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%) !important; }
.cs .orb.rg { border-color:#BF953F !important; } .cs .orb.rp { border-color:#C8CACE !important; }
.cs .orbs { width:320px !important; height:230px !important; top:14px !important; right:28px !important; }
.cs .ag-flow { animation:agflow 1.2s linear infinite; }
@keyframes agflow { to { stroke-dashoffset:-18; } }
.cs .ag-orbit { transform-origin:160px 100px; animation:agspin 24s linear infinite; }
@keyframes agspin { to { transform:rotate(360deg); } }
.cs .ag-pulse { transform-origin:160px 100px; animation:agpulse 3s ease-in-out infinite; }
@keyframes agpulse { 0%,100% { opacity:.55; transform:scale(.92); } 50% { opacity:1; transform:scale(1.08); } }
.cs .ag-cap { text-align:center; font-size:.68rem; letter-spacing:.14em; text-transform:uppercase; font-weight:700; color:#C8CACE; margin-top:2px; }
"""
CSS = CSS + DARK.replace("{","{").replace("}","}")

def orb(x, y, d, cls, ring=False):
    s = "border:5px solid;background:transparent;" if ring else ""
    return f'<div class="orb {cls}" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;{s}"></div>'

ORBS = ("<div class=\"orbs\">"
 '<svg viewBox="0 0 320 210" width="320" height="210" xmlns="http://www.w3.org/2000/svg">'
 '<defs>'
 '<linearGradient id="gG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#AA771C"/><stop offset=".25" stop-color="#BF953F"/><stop offset=".5" stop-color="#FCF6BA"/><stop offset=".75" stop-color="#B38728"/><stop offset="1" stop-color="#FBF5B7"/></linearGradient>'
 '<linearGradient id="gP" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#70737A"/><stop offset=".3" stop-color="#A7A9AE"/><stop offset=".5" stop-color="#FFFFFF"/><stop offset=".75" stop-color="#8D9096"/><stop offset="1" stop-color="#F2F3F5"/></linearGradient>'
 '<radialGradient id="gGlow"><stop offset="0" stop-color="#FCF6BA" stop-opacity=".45"/><stop offset="1" stop-color="#BF953F" stop-opacity="0"/></radialGradient>'
 '</defs>'
 '<circle cx="160" cy="100" r="62" fill="url(#gGlow)" class="ag-pulse"/>'
 '<circle cx="160" cy="100" r="48" fill="none" stroke="url(#gP)" stroke-width="1" stroke-dasharray="2 6" class="ag-orbit"/>'
 + "".join(f'<line x1="160" y1="100" x2="{x}" y2="{y}" stroke="url(#gG)" stroke-width="1.6" stroke-dasharray="4 5" class="ag-flow"/>' for x,y in [(48,34),(272,34),(298,140),(160,188),(22,140)])
 + "".join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#A7A9AE" stroke-opacity=".35" stroke-width="1"/>' for a,b,c,d in [(48,34),(272,34)] and [(48,34,272,34),(272,34,298,140),(298,140,160,188),(160,188,22,140),(22,140,48,34)])
 + "".join(f'<g><circle cx="{x}" cy="{y}" r="21" fill="url(#gP)" stroke="#000" stroke-width="1.5"/><text x="{x}" y="{y+3}" text-anchor="middle" font-size="7.6" font-weight="800" fill="#111" font-family="Inter,Arial,sans-serif" letter-spacing=".4">{t}</text></g>' for x,y,t in [(48,34,"MAP"),(272,34,"SOURCE"),(298,140,"SCREEN"),(160,188,"ENGAGE"),(22,140,"BRIEF")])
 + '<polygon points="160,68 188,84 188,116 160,132 132,116 132,84" fill="url(#gG)" stroke="#000" stroke-width="2"/>'
 '<text x="160" y="98" text-anchor="middle" font-size="9" font-weight="900" fill="#1A1200" font-family="Inter,Arial,sans-serif" letter-spacing=".6">HUMAN</text>'
 '<text x="160" y="110" text-anchor="middle" font-size="7" font-weight="700" fill="#1A1200" font-family="Inter,Arial,sans-serif">DECIDES</text>'
 '</svg>'
 '<div class="ag-cap">Human-led &middot; agent-powered</div>'
 "</div>")

def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{v}</td>" for v in row) + "</tr>" for row in rows)
    return f'<table class="t"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'

def cards(items, cls=""):
    tc = ["t-lilac", "t-coral", "t-mint", "t-ink"]
    return f'<div class="cards {cls}">' + "".join(
        f'<div class="card {tc[i % 4]}"><h4>{t}</h4><div>{b}</div></div>' for i, (t, b) in enumerate(items)) + "</div>"

def ul(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def note(t): return f'<div class="note">{t}</div>'
def p(t): return f"<p>{t}</p>"
def letter(label, t): return f'<div class="lbl">{label}</div><div class="letter">{t}</div>'
def code(label, t): return f'<div class="lbl">{label}</div><div class="code">{t}</div>'
def flow(steps): return '<div class="flow">' + '<span class="arr">→</span>'.join(f'<span class="step">{s}</span>' for s in steps) + "</div>"
def bars(rows): return '<div class="bars">' + "".join(
    f'<div class="brow"><div>{l}</div><div class="btrack"><div class="bfill" style="width:{w}%"></div></div><div><b>{v}</b></div></div>' for l, w, v in rows) + "</div>"

# ---------- charts (pure SVG, gold and platinum) ----------
_GDEF = ('<defs><linearGradient id="cg{n}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#8A6418"/><stop offset=".45" stop-color="#BF953F"/><stop offset=".8" stop-color="#FCF6BA"/><stop offset="1" stop-color="#D9B45A"/></linearGradient>'
         '<linearGradient id="cp{n}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#5E6168"/><stop offset=".5" stop-color="#A7A9AE"/><stop offset=".85" stop-color="#FFFFFF"/><stop offset="1" stop-color="#C8CACE"/></linearGradient>'
         '<linearGradient id="hg{n}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8A6418"/><stop offset=".6" stop-color="#BF953F"/><stop offset="1" stop-color="#FCF6BA"/></linearGradient>'
         '<linearGradient id="hp{n}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5E6168"/><stop offset=".6" stop-color="#A7A9AE"/><stop offset="1" stop-color="#F4F4F6"/></linearGradient></defs>')
_cid = [0]
def _n():
    _cid[0] += 1; return _cid[0]
_FONT = 'font-family="Inter,Arial,sans-serif"'

def chart(title, svg, source):
    return (f'<div class="chart"><div class="ct">{title}</div>{svg}'
            f'<div class="cs-src">Source: {source}</div></div>')

def charts(*items, cols=2):
    return f'<div class="chartgrid c{cols}">' + "".join(items) + "</div>"

def vbar(data, unit="", fmt="{:.2f}", dashed_last=False, w=520, h=260):
    n = _n(); pad_l, pad_b, pad_t = 20, 40, 30
    mx = max(v for _, v in data) * 1.15
    bw = (w - pad_l * 2) / len(data)
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for g in range(1, 4):
        y = pad_t + (h - pad_t - pad_b) * g / 4
        out.append(f'<line x1="{pad_l}" y1="{y:.0f}" x2="{w-pad_l}" y2="{y:.0f}" stroke="#2A2A2A" stroke-width="1"/>')
    for i, (lab, v) in enumerate(data):
        bh = (h - pad_t - pad_b) * v / mx; x = pad_l + i * bw + bw * 0.18; y = h - pad_b - bh
        last = dashed_last and i == len(data) - 1
        fill = f'url(#cp{n})' if last else f'url(#cg{n})'
        dash = ' stroke="#F4F4F6" stroke-dasharray="5 4" stroke-width="1.5" fill-opacity=".55"' if last else ''
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw*0.64:.0f}" height="{bh:.0f}" rx="4" fill="{fill}"{dash}/>')
        out.append(f'<text x="{x+bw*0.32:.0f}" y="{y-8:.0f}" text-anchor="middle" font-size="15" font-weight="800" fill="#F4F4F6" {_FONT}>{unit}{fmt.format(v)}</text>')
        out.append(f'<text x="{x+bw*0.32:.0f}" y="{h-pad_b+20:.0f}" text-anchor="middle" font-size="12.5" fill="#B4B5B9" {_FONT}>{lab}</text>')
    out.append(f'<line x1="{pad_l}" y1="{h-pad_b}" x2="{w-pad_l}" y2="{h-pad_b}" stroke="#55565B"/>')
    return "".join(out) + "</svg>"

def hbar(data, suffix="", w=520, row=40, label_w=190):
    n = _n(); h = row * len(data) + 10; mx = max(v for _, v, *_ in data) * 1.08
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for i, d in enumerate(data):
        lab, v = d[0], d[1]; plat = len(d) > 2 and d[2]
        y = 6 + i * row; bw = (w - label_w - 60) * v / mx
        out.append(f'<text x="0" y="{y+row*0.55:.0f}" font-size="12.5" fill="#E5E4E2" {_FONT}>{lab}</text>')
        out.append(f'<rect x="{label_w}" y="{y+6}" width="{w-label_w-60}" height="{row-16}" rx="4" fill="#161616"/>')
        out.append(f'<rect x="{label_w}" y="{y+6}" width="{bw:.0f}" height="{row-16}" rx="4" fill="url(#{"hp" if plat else "hg"}{n})"/>')
        out.append(f'<text x="{label_w+bw+8:.0f}" y="{y+row*0.6:.0f}" font-size="14" font-weight="800" fill="#F4F4F6" {_FONT}>{v:g}{suffix}</text>')
    return "".join(out) + "</svg>"

def growth_line(start_year, start_val, end_year, end_val, unit="$", suffix="bn", w=520, h=260):
    n = _n(); yrs = list(range(start_year, end_year + 1)); k = len(yrs) - 1
    r = (end_val / start_val) ** (1 / k)
    vals = [start_val * r ** i for i in range(k + 1)]
    pad_l, pad_r, pad_t, pad_b = 30, 30, 34, 36; mx = end_val * 1.12
    X = lambda i: pad_l + (w - pad_l - pad_r) * i / k
    Y = lambda v: h - pad_b - (h - pad_t - pad_b) * v / mx
    pts = " ".join(f"{X(i):.0f},{Y(v):.0f}" for i, v in enumerate(vals))
    area = f"{X(0):.0f},{h-pad_b} " + pts + f" {X(k):.0f},{h-pad_b}"
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n),
           f'<polygon points="{area}" fill="url(#cg{n})" fill-opacity=".22"/>',
           f'<polyline points="{pts}" fill="none" stroke="url(#hg{n})" stroke-width="3.5"/>']
    for i, v in enumerate(vals):
        out.append(f'<circle cx="{X(i):.0f}" cy="{Y(v):.0f}" r="4" fill="#FCF6BA"/>')
        out.append(f'<text x="{X(i):.0f}" y="{h-pad_b+20}" text-anchor="middle" font-size="12" fill="#B4B5B9" {_FONT}>{yrs[i]}</text>')
    for i in (0, k):
        out.append(f'<text x="{X(i):.0f}" y="{Y(vals[i])-12:.0f}" text-anchor="{'start' if i == 0 else 'end'}" font-size="15" font-weight="800" fill="#F4F4F6" {_FONT}>{unit}{vals[i]:.1f}{suffix}</text>')
    out.append(f'<line x1="{pad_l}" y1="{h-pad_b}" x2="{w-pad_r}" y2="{h-pad_b}" stroke="#55565B"/>')
    return "".join(out) + "</svg>"

def donut(parts, centre, sub, w=520, h=260):
    n = _n(); import math
    cx, cy, r, sw = 130, 130, 88, 34; tot = sum(v for _, v in parts); a = -math.pi / 2
    cols = [f"url(#cg{n})", f"url(#cp{n})", "#8A6418", "#70737A"]
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for i, (lab, v) in enumerate(parts):
        b = a + 2 * math.pi * v / tot
        x1, y1, x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a), cx + r * math.cos(b), cy + r * math.sin(b)
        big = 1 if b - a > math.pi else 0
        out.append(f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {big} 1 {x2:.1f},{y2:.1f}" fill="none" stroke="{cols[i%4]}" stroke-width="{sw}"/>')
        ly = 80 + i * 56
        out.append(f'<rect x="270" y="{ly}" width="16" height="16" rx="3" fill="{cols[i%4]}"/>')
        out.append(f'<text x="296" y="{ly+13}" font-size="13" fill="#E5E4E2" {_FONT}>{lab}</text>')
        out.append(f'<text x="296" y="{ly+34}" font-size="17" font-weight="800" fill="#F4F4F6" {_FONT}>{v:g}%</text>')
        a = b
    out.append(f'<text x="{cx}" y="{cy+2}" text-anchor="middle" font-size="22" font-weight="900" fill="#F4F4F6" {_FONT}>{centre}</text>')
    out.append(f'<text x="{cx}" y="{cy+22}" text-anchor="middle" font-size="11" fill="#B4B5B9" {_FONT}>{sub}</text>')
    return "".join(out) + "</svg>"

def stats(items):
    return '<div class="stats">' + "".join(
        f'<div class="stat"><div class="sv">{v}</div><div class="sl">{l}</div><div class="ss">{s}</div></div>' for v, l, s in items) + "</div>"


BANNER = (
    '<div class="banner">' + ORBS +
    '<span class="tag">Prepared for TritonExec · Genpact Critical Hire Outsourcing</span><br>'
    '<span class="tag ctag">RPO client: Genpact (NYSE: G) · C-suite &amp; Board · Europe and US</span>'
    ''
    '<div class="btitle">Critical <span class="pl">GTM leadership</span> search for <span class="co">agentic AI</span>, <span class="pl">Genpact</span></div>'
    '<div class="bsub">How I would deliver Genpact\'s C-suite and board-level commercial appointments across Europe and the US, embedded through TritonExec\'s CHO: human judgement at the centre, AI agents accelerating research, mapping and engagement</div>'
    '<div class="by"><b>Adam Baig</b> · Executive Search &amp; Critical Hire Delivery · London · '
    '<a href="https://www.linkedin.com/in/adambaiguk">LinkedIn</a> · <a href="https://peachbox-demo.streamlit.app">PeachBox. demo</a></div>'
    '</div><div class="stripe"></div>')

KPIS = '<div class="kpis">' + "".join(
    f'<div class="kpi"><div class="v">{v}</div><div class="l">{l}</div></div>' for v, l in [
        ("15+ yrs", "Executive search and headhunting by direct approach"), ("C-suite", "CRO, CCO and board-level commercial leadership"),
        ("Europe · US", "Search coverage for Genpact"), ("1 human", "Owns every candidate decision")]) + "</div>"

S = []

S.append(("Executive summary", p("This proposal sets out how I would deliver Genpact's C-suite and board-level commercial appointments across Europe and the US, embedded with Genpact through TritonExec's CHO: who to hire, where they sit today, how to secure them on seven-figure packages, and how success is measured.")
 + cards([
    ("The opportunity", "Genpact is repositioning as the Agentic Operations company. Its fastest-growing line is guided to grow at least 25% in 2026, and it needs C-suite commercial leaders who can sell AI-led outcomes to the boards of the world's largest enterprises."),
    ("The challenge", "The leaders who can do this are few, well paid and rarely on the market. Every major services firm, consultancy and AI platform wants the same people, and moving them means buy-outs, long notice and counter-offers."),
    ("The proposal", "A dedicated, research-led C-suite search capability inside Genpact: three search tracks, a mapped market across Europe and the US, board-standard assessment and a managed close. AI agents accelerate research; a search partner owns every decision."),
 ])
 + stats([
    ("2–3 wks", "Calibrated longlist", "From intake"),
    ("6–8 wks", "Assessed shortlist", "With written evaluations"),
    ("3 tracks", "Search approach", "Incumbent, step-up and adjacent-sector"),
    ("Europe · US", "Search coverage", "Mapped by market and hub"),
 ])))

S.append(("The brief", p(
    "<b>The mandate.</b> TritonExec's Critical Hire Outsourcing partnership with Genpact has been renewed and is expanding. "
    "I would be assigned to Genpact, working with a Genpact email and as part of its executive hiring team, delivering C-suite and board-level commercial appointments across Europe and the US. "
    "This proposal uses public information only. No client data or real candidates are used.")
 + cards([
    ("What Genpact needs", ul(["C-suite commercial leaders who can sell agentic AI outcomes at board level", "Appointments across Europe and the US, often on seven-figure packages", "Confidential, high-quality searches delivered at pace"])),
    ("What the CHO model adds", ul(["A dedicated search partner embedded inside Genpact", "Executive search rigour at RPO pace and cost", "Market intelligence that shapes each role, slate and offer"])),
    ("How I'd be measured", ul(["Time to longlist, shortlist and appointment", "Quality of slate and hiring manager confidence", "Offer-accept, retention and first-year performance of appointees"])),
 ])))

S.append(("Who Genpact is", p("Genpact began in 1997 as GE Capital International Services, the operations engine inside General Electric. It became independent in 2005, listed on the New York Stock Exchange in 2007, and has grown into a $5bn business running critical operations for many of the world's largest enterprises. In 2026 it repositioned itself as <b>the Agentic Operations company</b>: AI agents carry out enterprise work, while human experts handle exceptions, train the models and keep everything within governance.")
 + flow(["1997 · GECIS, inside GE", "2005 · Independent", "2007 · NYSE listing", "2024 · BK Kalra appointed CEO", "2026 · Agentic Operations and Genpact Onyx"])
 + table(["Item", "Detail"], [
    ["Positioning", "\"The Agentic Operations company\": frontier AI combined with deep process intelligence; model agnostic"],
    ["2025 results", "Net revenues $5.08bn, up 6.6%; net income $552m"],
    ["Growth engine", "Advanced Technology Solutions, $1.2bn in 2025, up 17%; guided to grow at least 25% in 2026"],
    ["2026 outlook", "Group net revenue growth of at least 7%"],
    ["Commercial model", "Moving from selling services to underwriting outcomes; most new agentic clients sign outcome-based deals"],
    ["Platforms", "Genpact Onyx (agentic operations platform, Nov 2026), riskCanvas and the Banking Analyst Suite"],
    ["Alliances", "Expanded Google Cloud alliance (May 2026) for agentic solutions in the Office of the CFO"],
    ["Leadership", "President and CEO Balkrishan \"BK\" Kalra; Vijay Vijayasankar, Global Agentic AI Officer"],
    ["Scale", "125,000+ people in 30+ countries; listed on NYSE (G)"],
    ["Strategy", "Acquired XponentL Data (2025) to strengthen data and AI"],
    ["Core verticals", "Banking, capital markets and insurance; consumer goods and retail; life sciences and healthcare; hi-tech; manufacturing"],
 ])
 + charts(
    chart("Genpact net revenues ($bn)", vbar([("2023", 4.48), ("2024", 4.77), ("2025", 5.08), ("2026 guided", 5.44)], unit="$", dashed_last=True), "Genpact annual results; 2026 at guided growth of at least 7%"),
    chart("2025 growth by business line", hbar([("Advanced Technology Solutions", 17.0), ("Genpact overall", 6.6, True), ("Core Business Services", 3.7, True)], suffix="%", label_w=215), "Genpact Q4 and FY2025 results, Feb 2026"),
 )
 + cards([
    ("UK banking", "Genpact is taking an outcomes-over-headcount agentic pitch to UK banks, led by its Financial Services head for Europe and APAC, based in the UK."),
    ("Financial crime", "Europe is moving fastest in financial crime. Genpact was named a Leader in Everest Group's FCC Operations assessment for the sixth year running (Nov 2026)."),
    ("Continental Europe", "Its April 2026 research found 82% of European companies expect agentic AI to fundamentally change how they operate."),
 ])
 + note("What this means for hiring: Genpact is now selling AI-led outcomes, not headcount. Its European sales leaders must win C-suite transformation deals on outcome-based terms, and every major services firm is competing for those same people.")))

S.append(("Market and demand: C-suite leadership in the agentic AI era", p("Agentic AI is expanding the technology services market and rewriting how it is sold. Demand for leaders who can sell it is rising far faster than supply.")
 + stats([
    ("92%", "of executives say agentic AI will fundamentally change business operations", "Genpact and HFS Research, Apr 2026"),
    ("82%", "of European companies expect agentic AI to fundamentally change how they operate", "Genpact, Apr 2026"),
    ("45%", "of enterprises expect to increase AI spending, including agentic", "BCG IT Spending Pulse, 2026"),
    ("72%", "of employers report difficulty hiring; AI and IT among the hardest roles", "ManpowerGroup, 2026"),
 ])
 + charts(
    chart("Global agentic AI market ($bn)", growth_line(2026, 19.33, 2033, 205.88), "MarketsandMarkets, 2026 (40.2% CAGR; path shown at constant growth)"),
    chart("Forecast annual growth rates", hbar([("Agentic AI software spend, 2025–30", 62.7), ("Agentic AI market, 2026–33", 40.2), ("Tech services to 2030 (6–8%)", 7, True)], suffix="%", label_w=240), "Gartner, Feb 2026; MarketsandMarkets, 2026; BCG, Feb 2026"),
 )
 + charts(
    chart("Employers struggling to hire (%)", vbar([("2006", 40), ("2026", 72), ("Large firms, 2026", 74)], fmt="{:.0f}") , "ManpowerGroup Global Talent Shortage, 2026"),
    chart("New value agentic AI adds to tech services by 2030 ($bn)", hbar([("BCG: net new market", 200), ("McKinsey: incremental spend (upper)", 400, True), ("McKinsey: incremental spend (lower)", 100, True)], label_w=225), "BCG, Feb 2026; McKinsey, 2026"),
 )
 + table(["Then", "Now"], [
    ["Selling people and process (FTEs, SLAs)", "Selling outcomes, often priced on results"],
    ["Long renewals of existing scope", "New-logo transformation deals with C-suite buyers"],
    ["\"AI experience\" was a nice extra", "AI fluency is now a screen for senior sellers"],
    ["Sales leader sells alone", "Leader orchestrates pursuit teams, partners and solution experts"],
 ]) + note("The hiring implication: Genpact needs C-suite commercial leaders who can credibly explain what AI agents will change in a client's operations, and who can build deals around it.")))

S.append(("Roles in scope: C-suite and board, Europe and US", table(["Role", "Remit", "What great looks like"], [
    ["Chief Revenue Officer / Chief Commercial Officer", "Global or regional revenue, sales and client leadership", "Has led a multi-billion services or technology revenue line; trusted by boards and investors"],
    ["Chief Growth Officer", "New markets, new offers and inorganic growth", "Has built a new business line or market from the ground up"],
    ["CEO / President, Europe", "Full regional P&amp;L across Europe", "Has run a multi-country services business with board accountability"],
    ["CEO / President, Americas or US", "Full P&amp;L for Genpact's largest market", "Has led a large US services business through transformation"],
    ["Global Industry Leader (Banking &amp; Insurance, CPG &amp; Retail, Life Sciences, Hi-Tech, Manufacturing)", "Global vertical strategy, revenue and client relationships", "Deep industry credibility; CXO relationships across the vertical"],
    ["Chief Client Officer / Head of Strategic Accounts", "Growth of Genpact's largest global clients", "Has grown $100m+ client relationships over many years"],
    ["Global Head of Alliances and Partnerships", "Hyperscaler and AI platform co-sell", "Joint go-to-market with Microsoft, AWS, Google Cloud, Salesforce and others"],
    ["SVP and Regional Managing Director layer", "The leadership bench beneath the C-suite", "Succession-ready leaders with growing remits"],
    ["Board and non-executive appointments (as required)", "Governance and strategic oversight", "Board experience in technology, services or financial services"],
 ]) + note("Every role is agreed at intake with the hiring executive: remit, reporting line, location, package range and which search tracks apply.")))

S.append(("Three search tracks", p("At this level there is no single right profile. Each search runs one or more tracks, agreed at intake according to risk appetite, budget and urgency, so Genpact sees a calibrated mix rather than one type of candidate.")
 + table(["Track", "Who they are", "Strengths", "Watch-outs"], [
    ["1. Proven incumbent", "Already in the role, at a peer or larger organisation", "Lowest risk and fastest impact; easiest to support at board level", "Highest cost, share buy-outs, long notice and the strongest counter-offers"],
    ["2. Step-up leader", "The proven number two, ready for the top job", "Highly motivated, strong acceptance, often outperform; better value", "Needs deeper assessment, referencing and onboarding support"],
    ["3. Adjacent-sector leader", "A senior leader from a hyperscaler, consultancy or AI platform", "Brings the agentic AI credibility Genpact is selling", "Must prove they can run a services P&amp;L and delivery-led client relationships"],
 ])
 + note("TritonExec's own research shows the shift: in 2022, 72% of executive hires for IT services and consultancy firms came from competitors, falling to less than half more recently. Searching beyond direct competitors is now normal at this level.")))

S.append(("C-suite leadership profile and assessment", p("A board-standard assessment, agreed with the hiring executive at intake and applied consistently to every candidate.")
 + table(["Dimension", "What great looks like", "How it is tested"], [
    ["Scale of leadership", "Has led revenue, P&amp;L and teams at the size Genpact needs", "Structured career interview; verified numbers"],
    ["Commercial impact", "Repeatedly won and grown large, multi-year transformation relationships", "Deal and account walk-throughs: size, buyer, competition, outcome"],
    ["Agentic AI credibility", "Explains AI-led outcomes in a board's language and has sold them", "Live discussion of an AI-led outcome they delivered"],
    ["Board and investor presence", "Trusted by CEOs, boards and investors", "CEO and board-level interviews; referee evidence"],
    ["Leadership and culture", "Builds and keeps strong leadership teams", "Who they hired, developed and promoted, and where those people are now"],
    ["Integrity and judgement", "Sound decisions under pressure; clean record", "In-depth 360° referencing, background, regulatory and media checks"],
 ])
 + cards([
    ("In-depth referencing", "On-list and off-list 360° references from former bosses, peers, team members and clients."),
    ("Leadership assessment", "Psychometric and leadership assessment where Genpact's process requires it."),
    ("Due diligence", "Background, qualifications, regulatory, conflict-of-interest and media checks before offer."),
 ])))

S.append(("Target-company and market plan: Europe and US", p("Where Genpact's future C-suite commercial leaders sit today, which firms I would target, in which markets, and how I would approach each group. Indicative, and validated with live market data and TritonExec's off-limits list before any approach.")
 + table(["Tier", "Target companies", "Titles to approach", "Approach and watch-outs"], [
    ["1. Direct competitors", "Accenture Operations, Cognizant, EXL, Capgemini (incl. WNS), TCS, Infosys, Wipro, HCLTech, IBM Consulting, NTT DATA, Concentrix, Sutherland, Teleperformance, Firstsource, TaskUs, Conduent, Foundever, TTEC, DXC Technology, CGI, LTIMindtree, Tech Mahindra, Mphasis, Hexaware, Coforge, Sopra Steria, Eviden (Atos)", "CRO, CCO, President or CEO of a region or industry, Global Industry Head, Chief Client Officer", "Most relevant and hardest to move. Discreet, personal approach. Expect share buy-outs, long notice and strong counter-offers"],
    ["2. Consulting and transformation", "Deloitte, EY, KPMG, PwC; McKinsey (QuantumBlack), BCG X, Bain; Publicis Sapient, Capco", "Senior Partner, Managing Partner, Global Industry or AI Practice Leader", "Board-level client access and outcome selling. Partner economics make the case for growth, scope and equity, not base pay"],
    ["3. AI and data platforms", "Microsoft, AWS, Google Cloud, Databricks, Snowflake, UiPath, ServiceNow, Salesforce, SAP, Oracle, Celonis, Automation Anywhere, Pega, Appian; enterprise AI firms such as Mistral AI and Cohere", "Corporate VP, General Manager, Regional or Industry President, Chief Revenue Officer", "Deep AI credibility. Test appetite for a services P&amp;L; equity buy-outs are often large"],
    ["4. AI-native and digital engineering", "Thoughtworks, EPAM, Endava, Globant, GFT Technologies, Reply, Kainos, Valtech, Faculty", "CEO, President, CRO, Chief Growth Officer", "Entrepreneurial leaders with hands-on agentic delivery. Strong fit for growth mandates"],
    ["5. Financial crime and RegTech", "Quantexa, NICE Actimize, ComplyAdvantage, SymphonyAI, Featurespace (Visa)", "CEO, CRO, Chief Commercial Officer, President of a region", "Deep financial crime domain where Genpact is investing; often PE or VC-backed, so equity is central"],
    ["6. Step-up leaders", "Proven number twos across tiers 1 to 5", "SVP, Deputy CEO, Regional Managing Director", "Ready for the top job. High acceptance; needs stronger assessment and onboarding"],
 ])
 + charts(chart("Target firms mapped by tier", hbar([("Direct competitors", 27), ("Consulting and transformation", 9, True), ("AI and data platforms", 16), ("AI-native and digital engineering", 9, True), ("Financial crime and RegTech", 5)], label_w=230), "Target map in this proposal; validated with live data before any approach"), cols=1)
 + table(["Market", "Hubs", "Firms to prioritise", "Buyers they should know"], [
    ["United States · phase 1", "New York, Boston, Chicago, Dallas, San Francisco Bay Area", "Accenture, Cognizant, EXL, IBM, Concentrix, TaskUs, Conduent; hyperscaler and platform leadership teams", "JPMorgan Chase, Citi, Bank of America, Wells Fargo, MetLife, Prudential, AIG, UnitedHealth"],
    ["UK &amp; Ireland · phase 1", "London, Dublin", "Accenture, Cognizant, EXL, Capgemini, TCS, Infosys, IBM, NTT DATA, Big Four; hyperscaler leadership in London and Dublin", "HSBC, Barclays, Lloyds, NatWest, Aviva, Legal &amp; General"],
    ["DACH · phase 1", "Frankfurt, Munich, Zurich", "Accenture, Capgemini, IBM, NTT DATA, TCS, HCLTech, GFT Technologies, Big Four", "Deutsche Bank, Commerzbank, Allianz, Munich Re, UBS, Zurich, Swiss Re, Siemens"],
    ["France · phase 2", "Paris", "Capgemini, Sopra Steria, Eviden (Atos), Accenture, Teleperformance, Big Four", "BNP Paribas, Société Générale, AXA, Crédit Agricole"],
    ["Netherlands · phase 2", "Amsterdam", "Accenture, Cognizant, TCS, Infosys, Capgemini, Sopra Steria", "ING, ABN AMRO, Rabobank, Philips"],
    ["Southern Europe · phase 3", "Madrid, Milan", "NTT DATA, Accenture, Reply, Capgemini", "Santander, BBVA, Intesa Sanpaolo, UniCredit, Generali"],
 ])
 + cards([
    ("Why the US, UK and DACH first", "Genpact's largest market is the US, and the UK and DACH hold the biggest concentrations of banking, insurance and industrial buyers in Europe."),
    ("Off-limits first", "Every target firm is checked against TritonExec's client list and Genpact's own conflicts before any approach."),
    ("Language and market", "German and French-speaking leaders are mapped separately for DACH and France, where boardroom relationships are won in the local language."),
 ])))

S.append(("Search strategy", p("Starting points, refined after calibration with the hiring executive.")
 + code("LinkedIn Recruiter · C-suite commercial leaders",
   '("Chief Revenue Officer" OR "Chief Commercial Officer" OR "Chief Growth Officer" OR President OR CEO OR "Global Head")\nAND ("agentic" OR "generative AI" OR "AI transformation" OR "intelligent automation" OR "data and AI")\nAND ("IT services" OR "business process" OR "digital transformation" OR consulting)\nAND (Europe OR EMEA OR "United States" OR Americas)\nNOT (recruiter OR "talent acquisition")')
 + code("Google X-ray · senior platform and alliance leaders",
   'site:linkedin.com/in ("General Manager" OR "Corporate Vice President" OR "Regional President") (Microsoft OR AWS OR "Google Cloud" OR Databricks OR Salesforce OR ServiceNow) ("financial services" OR industry) -jobs -recruiter')
 + cards([
    ("Market signals", "Leadership changes, mergers, activist or PE activity, missed targets and reorganisations that open C-suite leaders to a conversation."),
    ("Boards, investors and networks", "Board members, PE operating partners and former CEOs who know who is ready, and who is not."),
    ("Trusted referrals", "Every leader engaged is asked who they rate most highly, building a private map of the market for Genpact."),
 ])))

S.append(("Approaching C-suite and board-level candidates", p("Leaders at this level are rarely on the market and never respond to adverts. Every approach is researched, discreet and personal, protecting Genpact's brand and the candidate's position.")
 + table(["Stage", "What happens", "What the hiring executive gets"], [
    ["Market map", "Every relevant leader across the six tiers and three tracks identified and prioritised", "A clear view of who exists, who is movable and at what cost"],
    ["Discreet approach", "Personal, researched approach under a code name; Genpact named only once confidentiality is agreed", "Brand protected; no noise in the market"],
    ["Exploratory conversation", "Motivation, career goals, total compensation, equity, notice, non-competes and counter-offer risk qualified", "Only genuinely interested, realistic candidates progress"],
    ["Shortlist and assessment", "Board-standard assessment against the agreed profile; referencing started early", "A written evaluation of every candidate, not a stack of CVs"],
    ["Offer and close", "Package and buy-out modelled, counter-offer pre-empted, resignation and notice managed", "Offers that land, and appointees who start"],
 ])))

S.append(("Compensation and offer strategy", p("At seven-figure level, the offer is won or lost in the detail. I model the full package early with Genpact's reward team, so there are no surprises at offer stage.")
 + table(["Element", "What I manage"], [
    ["Base and annual bonus", "Benchmarked against the candidate's current package and the market in each country"],
    ["Long-term incentives", "Restricted and performance shares; vesting and performance conditions explained clearly"],
    ["Buy-outs", "Unvested shares and deferred bonuses the candidate would forfeit, valued and agreed early"],
    ["Notice, garden leave and non-competes", "3 to 12 months in Europe; US non-compete rules vary by state; start dates planned around them"],
    ["Relocation and mobility", "Transatlantic moves, tax and family considerations handled with Genpact's mobility team"],
    ["Counter-offers", "Discussed from the first conversation and revisited at every stage"],
 ]) + note("The aim is a fair, competitive offer that the candidate accepts and that Genpact's board is comfortable with.")))

S.append(("Search timeline", flow(["Weeks 0–1 · Intake and profile", "Weeks 2–3 · Calibrated longlist", "Weeks 6–8 · Assessed shortlist", "Weeks 8–12 · CEO and board interviews", "Offer, notice and onboarding"])
 + p("A typical C-suite search runs three to six months from intake to start date, depending on notice periods. I keep candidates and Genpact informed at every stage, and support onboarding through the first 100 days.")))

S.append(("Working inside Genpact", p("Through the CHO I would be part of Genpact's executive hiring team, with a Genpact email and direct access to hiring executives, while drawing on TritonExec's research, network and search methods.")
 + table(["Situation", "How I handle it"], [
    ["Brief is too narrow", "Show the market map and the three tracks, then agree which must-haves to relax"],
    ["\"Only from competitor X\"", "Share who is movable and why; widen to adjacent sectors with evidence"],
    ["Slow feedback from busy executives", "Agree feedback times at intake; book debriefs alongside interviews"],
    ["Changing goalposts", "Re-run the profile together and confirm in writing"],
    ["Several stakeholders", "One agreed decision-maker per search, with HR, reward and the business aligned from day one"],
 ]) + note("I have done this before: on the Ichthys LNG project I used talent mapping to prove scarcity and reset a hyper-niche brief, and the critical roles were filled on time.")))

S.append(("Agentic AI in the CHO delivery model", p("I practise what the client sells: AI agents handle the repetitive work, and people make every judgement call.")
 + table(["Stage", "AI agent does", "Search partner decides"], [
    ["Market mapping", "Builds and refreshes talent maps from public data", "Decides which tiers and people matter"],
    ["Signal monitoring", "Flags leadership moves, reorganisations and deal wins", "Judges timing and relevance"],
    ["Research", "Summarises a leader's career, deals and public views", "Checks facts and forms a view"],
    ["Outreach", "Drafts a personal first message", "Edits, approves and sends every message"],
    ["Scheduling &amp; admin", "Proposes interview slots and reminders", "Manages candidates and hiring managers"],
    ["Assessment", "Structures notes against the scorecard", "Makes the recommendation"],
 ])
 + ul(["<b>Guardrails:</b> no automated rejections, explainable matching, GDPR consent records",
       "<b>Bias checks:</b> compare shortlist diversity with the wider talent pool",
       "<b>Measured:</b> compare AI-assisted and manual outreach on response and shortlist quality"])))

S.append(("PeachBox.: applied AI in search delivery", '<div class="pb">' + p("<b>PeachBox.</b> is the AI sourcing platform I designed and built. It turns a plain-English brief into a ranked shortlist, explains why each person matches, and drafts outreach that a recruiter approves before anything is sent.")
 + ul(["Brief to ranked shortlist with a \"why this match\" panel",
       "Recruiter-approved, personalised outreach",
       "Six-stage pipeline with conversion by stage and channel",
       "UK GDPR consent records and an audit log"])
 + p('Watch the demo: <a href="https://peachbox-demo.streamlit.app">peachbox-demo.streamlit.app</a>') + "</div>"
 + note("Inside the CHO I would use only Genpact's and TritonExec's approved tools and data. PeachBox. shows how I think about agentic AI in recruitment.")))

S.append(("Governance, cadence and KPIs", table(["Cadence", "What happens"], [
    ["Weekly", "Search progress review with each hiring executive; risks and next steps"],
    ["Fortnightly", "Market insight note: leadership moves, pay trends and competitor hiring across Europe and the US"],
    ["Monthly", "Programme report to Genpact's executive talent leadership and TritonExec"],
    ["Quarterly", "Succession and leadership planning input for the next wave of appointments"],
 ])
 + table(["KPI", "Target to agree"], [
    ["Time to calibrated longlist", "Within 2–3 weeks of intake"],
    ["Time to assessed shortlist", "Within 6–8 weeks"],
    ["Shortlist quality", "At least 3 candidates the hiring executive wants to meet"],
    ["Offer-accept", "90%+"],
    ["Diversity of slates", "In line with or above the available talent pool"],
    ["Retention and performance", "Appointees in role and performing at 12 months"],
 ])))

S.append(("Business development capability", p("The mandate is delivery-led, and excellent delivery is the strongest route to growing the account.")
 + ul(["Identify adjacent leadership needs inside the client: new regions, practices and acquisitions",
       "Use market intelligence to open conversations on new mandates with client leadership",
       "Feed qualified referrals and leads to TritonExec partners"])))

S.append(("First 90-day plan", table(["When", "What I deliver"], [
    ["Days 1–30", "Onboard inside Genpact; learn the leadership agenda, reward framework and hiring process; intake for each live C-suite search; first market maps"],
    ["Days 31–60", "Calibrated longlists across Europe and the US; discreet approaches live; first assessed shortlists; weekly reviews running"],
    ["Days 61–90", "CEO and board interviews; first offers modelled with reward; first market insight report shared with Genpact and TritonExec leadership"],
 ])))

S.append(("Summary of fit", cards([
    ("Executive search by direct approach", "15+ years headhunting senior commercial leaders, including CRO and CCO searches, entirely by direct approach."),
    ("Europe and US reach", "Searches delivered across the UK &amp; Ireland, DACH, France, the Netherlands, Southern Europe and the US."),
    ("Led businesses myself", "Founded one search firm and co-founded another, winning private equity backing by presenting to James Caan, so I understand what a CEO and board expect from a senior hire."),
    ("Trusted by demanding stakeholders", "Evidence-led partner to VPs of Sales and Managing Directors, as on the Ichthys LNG project."),
    ("Candidates who accept", "90–95% offer-accept by qualifying motivation, package and counter-offer risk from the first conversation."),
    ("Agentic AI builder", "Built PeachBox. and H.E.L.I.O.S.; Google AI, Cloud and Cybersecurity certified, so I speak the language Genpact is selling."),
], "two")))

def nav():
    return '<div class="nav">' + "".join(
        f'<a href="#s{i+1}" class="c-{COLS[i % 4]}">{i+1:02d} {t}</a>' for i, (t, _) in enumerate(S)) + "</div>"

def block(i):
    t, body = S[i]
    return (f'<div class="block" id="s{i+1}"><div class="bh c-{COLS[i % 4]}">'
            f'<small>SECTION {i+1:02d}</small>{t}</div><div class="bb">{body}</div></div>')

FOOTER = ('<div class="footer">Prepared by Adam Baig for TritonExec (Genpact CHO) · London, UK · Built on public information only · '
          '<a href="https://peachbox-demo.streamlit.app">PeachBox. demo</a></div>')

def full_html():
    return BANNER + KPIS + nav() + "".join(block(i) for i in range(len(S))) + FOOTER
