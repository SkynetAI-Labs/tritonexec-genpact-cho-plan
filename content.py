# TritonExec case study: Genpact CHO, Europe Sales GTM. Used by app.py (Streamlit) and build_preview.py.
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
    '<span class="tag ctag">RPO client: Genpact (NYSE: G) · Europe Sales GTM</span>'
    ''
    '<div class="btitle">Critical <span class="pl">GTM leadership</span> search for <span class="co">agentic AI</span>, <span class="pl">Genpact</span></div>'
    '<div class="bsub">How I would deliver Europe Sales GTM leadership hires for Genpact inside TritonExec\'s CHO: human judgement at the centre, AI agents accelerating research, mapping and engagement</div>'
    '<div class="by"><b>Adam Baig</b> · Executive Search &amp; Critical Hire Delivery · London · '
    '<a href="https://www.linkedin.com/in/adambaiguk">LinkedIn</a> · <a href="https://peachbox-demo.streamlit.app">PeachBox. demo</a></div>'
    '</div><div class="stripe"></div>')

KPIS = '<div class="kpis">' + "".join(
    f'<div class="kpi"><div class="v">{v}</div><div class="l">{l}</div></div>' for v, l in [
        ("15+ yrs", "Headhunting senior sales and GTM leaders"), ("CRO · CCO · VP", "Senior levels placed by direct approach"),
        ("90–95%", "Offer-accept, by targeting step-up leaders"), ("1 human", "Owns every candidate decision")]) + "</div>"

S = []

S.append(("Executive summary", p("This proposal sets out how I would deliver Genpact's European commercial leadership appointments inside TritonExec's CHO: who to hire, where they sit today, how to secure them, and how success is measured.")
 + cards([
    ("The opportunity", "Genpact is repositioning as an agentic operations business. Its fastest-growing line is guided to grow at least 25% in 2026, and Europe needs commercial leaders who can sell AI-led outcomes."),
    ("The challenge", "Every major services firm, consultancy and AI platform is competing for the same small pool of proven leaders, and 72% of employers already report difficulty hiring."),
    ("The proposal", "A dedicated, research-led search programme across six talent tiers and five European markets. AI agents accelerate research and engagement; a search partner owns every decision."),
 ])
 + stats([
    ("2–3 wks", "First calibrated shortlist", "From intake"),
    ("90%+", "Offer-accept target", "By targeting step-up leaders"),
    ("6 tiers", "Talent pools mapped", "Competitors to RegTech"),
    ("5 markets", "European coverage", "UK &amp; Ireland, DACH, France, NL, Southern Europe"),
 ])))

S.append(("The brief", p(
    "<b>The scenario.</b> From public information, TritonExec\'s largest Executive RPO / CHO partnership is with Genpact, now renewed and expanding. "
    "I would own delivery of senior Sales GTM hires for Europe: leaders who can sell Genpact\'s agentic, outcome-based transformation to enterprise buyers. "
    "This plan uses only public information. No client data or real candidates are used.")
 + cards([
    ("What the client needs", ul(["SVP, MD and VP-level commercial leaders who can sell agentic AI outcomes, not headcount", "Appointments across Europe's priority markets", "Pace, without compromising a very high bar"])),
    ("What CHO adds", ul(["A dedicated search partner embedded in the client's hiring agenda", "Executive search rigour at RPO pace and cost", "Market intelligence that shapes the hiring plan and the offer"])),
    ("How I'd be measured", ul(["Time to shortlist and time to appointment", "Hiring manager acceptance of shortlisted candidates", "Offer-accept and first-year performance of appointees"])),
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

S.append(("Market and demand: GTM leadership in the agentic AI era", p("Agentic AI is expanding the technology services market and rewriting how it is sold. Demand for leaders who can sell it is rising far faster than supply.")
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
 ]) + note("The hiring implication: we need commercial leaders who can credibly explain what AI agents will change in a client's operations, and who can build deals around it.")))

S.append(("Roles in scope: Europe Sales GTM", table(["Role", "What they do", "Signals that matter"], [
    ["SVP / Managing Director, Europe", "Owns the European P&amp;L, bookings and the commercial leadership team", "Has run a multi-country services business; board-level client relationships"],
    ["Country Head (UK &amp; Ireland, DACH, France)", "Leads the market, its top clients and the local sales team", "Built a country business; local-language C-suite network"],
    ["VP Sales, Europe", "Owns regional bookings and the sales leadership team", "Scaled a services or tech sales org; large transformation deals"],
    ["Client Partner / Global Client Partner", "Grows a portfolio of strategic accounts", "Multi-year relationships with C-suite; account growth record"],
    ["Industry Sales Leader (Banking &amp; Insurance, CPG &amp; Retail, Life Sciences, Hi-Tech, Manufacturing)", "Wins new logos in one vertical", "Domain credibility; references from industry buyers"],
    ["AI &amp; Data Solution Sales Leader", "Sells agentic AI, data and automation offerings", "Has sold AI/data outcomes, not just licences"],
    ["Alliance / Partner Sales Leader", "Co-sells with hyperscalers and AI platforms", "Joint pipeline with Microsoft, AWS, Google, Databricks, Salesforce"],
    ["Deal / Pursuit Leader", "Shapes and closes complex deals", "Large-deal architecture; outcome-based pricing"],
 ])))

S.append(("Leadership profile and assessment criteria", p("Agreed with hiring managers at intake, then calibrated on five real profiles in week one.")
 + table(["Dimension", "What great looks like", "How I test it"], [
    ["Commercial track record", "Consistently over quota on large, multi-year deals", "Deal walk-through: size, buyer, competition, why they won"],
    ["AI credibility", "Can explain agentic AI in a buyer's language and has sold it", "Ask for a live example of an AI-led outcome they sold"],
    ["Executive presence", "Trusted by CXOs; leads, not just presents", "References from clients and former bosses"],
    ["Team building", "Hires and develops strong sellers", "Who did they hire, and where are they now?"],
    ["Ownership", "Builds pipeline from scratch in a new market", "New-logo stories, not inherited accounts"],
 ]) + note("I target leaders ready to step up, not only people already in the exact role. They say yes more often and tend to outperform.")))

S.append(("Europe target-company and market plan", p("Where Genpact's future European sales leaders sit today, which firms I would target, in which countries, and how I would approach each group. Indicative, and validated with live market data and TritonExec's off-limits list before any approach.")
 + table(["Tier", "Target companies", "Titles to approach", "Approach and watch-outs"], [
    ["1. Direct competitors", "Accenture Operations, Cognizant, EXL, Capgemini (incl. WNS), TCS, Infosys, Wipro, HCLTech, IBM Consulting, NTT DATA, Concentrix, Sutherland, Teleperformance, Firstsource, TaskUs, Conduent, Foundever, TTEC, DXC Technology, CGI, LTIMindtree, Tech Mahindra, Mphasis, Hexaware, Coforge, Sopra Steria, Eviden (Atos)", "Client Partner, MD Financial Services, VP / Head of Sales for a country or region, Global Account Director", "Most relevant, hardest to move. Discreet direct approach and referrals. Expect counter-offers and long notice; qualify early"],
    ["2. Consulting and transformation", "Deloitte, EY, KPMG, PwC; McKinsey (QuantumBlack), BCG X, Bain; Publicis Sapient, Capco", "Director or Associate Partner in AI, data and operations transformation", "Strong C-suite access and outcome selling. Target Director level, below the partner pay jump; sell the growth story"],
    ["3. AI and data platforms", "Microsoft, AWS, Google Cloud, Databricks, Snowflake, UiPath, ServiceNow, Salesforce, SAP, Oracle, Celonis, Automation Anywhere, Pega, Appian; enterprise AI model firms such as Mistral AI and Cohere", "Industry Director FSI, Head of Partner or Alliance Sales, Enterprise Sales Director", "Deep AI credibility. Many want a services role with bigger deals. Compare base and OTE carefully"],
    ["4. AI-native and digital engineering", "Thoughtworks, EPAM, Endava, Globant, GFT Technologies, Reply, Kainos, Valtech, Faculty", "Head of Sales, Client Partner, Director of AI and Data", "Hands-on agentic delivery and entrepreneurial leaders. Strong cultural fit for a growth mandate"],
    ["5. Financial crime and RegTech", "Quantexa, NICE Actimize, ComplyAdvantage, SymphonyAI, Featurespace (Visa)", "Sales Director Banking, Head of EMEA Sales, Strategic Account Director", "Deep financial crime domain, where Europe is moving fastest. Ideal for Genpact's FCC and Banking Analyst Suite push"],
    ["6. Step-up leaders", "Strong number twos and country heads across tiers 1–5", "Deputy MD, Head of a key account cluster, Sales Director", "Ready for a bigger remit. Higher acceptance and strong first-year performance"],
 ])
 + charts(chart("Target firms mapped by tier", hbar([("Direct competitors", 27), ("Consulting and transformation", 9, True), ("AI and data platforms", 16), ("AI-native and digital engineering", 9, True), ("Financial crime and RegTech", 5)], label_w=230), "TritonExec CHO target map in this proposal; validated with live data before any approach"), cols=1)
 + table(["Market", "Hubs", "Firms to prioritise", "Buyers they should know"], [
    ["UK & Ireland · phase 1", "London, Dublin", "Accenture, Cognizant, EXL, Capgemini, TCS, Infosys, IBM, NTT DATA, Kainos, Endava, Big Four; hyperscaler FSI teams in London and Dublin", "HSBC, Barclays, Lloyds, NatWest, Aviva, Legal &amp; General"],
    ["DACH · phase 1", "Frankfurt, Munich, Zurich", "Accenture, Capgemini, IBM, NTT DATA, TCS, HCLTech, GFT Technologies, Big Four", "Deutsche Bank, Commerzbank, Allianz, Munich Re, UBS, Zurich, Swiss Re, Siemens, BMW"],
    ["France · phase 2", "Paris", "Capgemini, Sopra Steria, Eviden (Atos), Accenture, Teleperformance, Big Four", "BNP Paribas, Société Générale, AXA, Crédit Agricole"],
    ["Netherlands · phase 2", "Amsterdam", "Accenture, Cognizant, TCS, Infosys, Capgemini, Sopra Steria", "ING, ABN AMRO, Rabobank, Philips"],
    ["Southern Europe · phase 3", "Madrid, Milan", "NTT DATA, Accenture, Reply, Capgemini", "Santander, BBVA, Intesa Sanpaolo, UniCredit, Generali"],
 ])
 + cards([
    ("Why UK and DACH first", "The largest concentrations of banking, insurance and industrial buyers, and Genpact's Europe financial services push is led from the UK."),
    ("Off-limits first", "Every target firm is checked against TritonExec's client list before any approach, so the search never damages another relationship."),
    ("Language and market", "German and French-speaking leaders are mapped separately for DACH and France, where client relationships are won in the local language."),
 ])))

S.append(("Search strategy", p("Starting points, refined after calibration.")
 + code("LinkedIn Recruiter · AI-era services sales leader, Europe",
   '("VP Sales" OR "Head of Sales" OR "Client Partner" OR "Sales Director" OR "Managing Director")\nAND ("generative AI" OR "agentic" OR "AI transformation" OR "intelligent automation" OR "data and AI")\nAND ("IT services" OR "digital transformation" OR "business process" OR consulting)\nAND (London OR Frankfurt OR Munich OR Paris OR Amsterdam OR Zurich)\nNOT (recruiter OR "talent acquisition")')
 + code("Google X-ray · partner and alliance sellers",
   'site:linkedin.com/in ("alliance" OR "partner sales" OR "co-sell") (Microsoft OR AWS OR Google Cloud OR Databricks OR Salesforce)\n("AI" OR "data") ("Director" OR "VP" OR "Head") Europe -jobs -recruiter')
 + cards([
    ("Market signals", "Leadership changes, reorganisations, acquisitions and big deal wins that make people open to a conversation."),
    ("Industry platforms", "Speakers, panellists and award winners on AI in services at Europe's leading industry events and analyst forums."),
    ("Trusted referrals", "Every leader engaged is asked to recommend the strongest commercial leaders they have worked alongside, building a private network for the client."),
 ])))

S.append(("Approaching senior and board-level candidates", p("Leaders at this level are rarely on the market and never respond to adverts. Every approach is researched, discreet and made personally, so the first contact protects the client's brand and the candidate's position.")
 + table(["Stage", "What happens", "What the hiring manager gets"], [
    ["Market map", "Every relevant leader across the six tiers identified and prioritised", "A clear view of who exists, who is movable and at what cost"],
    ["Discreet approach", "Personal, researched approach; client named only once confidentiality is agreed", "Brand protected; no noise in the market"],
    ["Exploratory conversation", "Motivation, career goals, total compensation, notice and counter-offer risk qualified", "Only genuinely interested, realistic candidates progress"],
    ["Shortlist and assessment", "Structured interview against the agreed scorecard; references taken early", "A written assessment for every candidate, not a stack of CVs"],
    ["Offer and close", "Package benchmarked, counter-offer pre-empted, resignation and notice managed", "Offers that land, and appointees who start"],
 ])
 + ul(["Client named only once the candidate has engaged and confidentiality is agreed",
       "Motivation, total compensation, notice, garden leave and counter-offer risk qualified at the first conversation",
       "Long-cycle candidates managed with regular, honest updates through every stage",
       "Every shortlist presented with a written assessment, not a stack of CVs"])))

S.append(("Stakeholder and hiring manager partnership", p("Senior hiring managers expect a search partner who brings evidence and holds the line on quality. I lead with market data, clear options and pace.")
 + table(["Situation", "How I handle it"], [
    ["Brief is too narrow", "Show the market map, then agree which must-haves to relax"],
    ["\"Only from competitor X\"", "Share who's movable and why; widen to tiers 2–6"],
    ["Slow feedback", "Agree 48-hour feedback up front; book debriefs with interviews"],
    ["Changing goalposts", "Re-run the scorecard together and confirm in writing"],
 ]) + note("I've done this before: on the Ichthys LNG project I used talent mapping to prove scarcity and widen a hyper-niche brief, and the critical roles were filled on time.")))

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
 + note("Inside the CHO I would use only TritonExec's and the client's approved tools and data. PeachBox. shows how I think about agentic AI in recruitment.")))

S.append(("Governance, cadence and KPIs", table(["Cadence", "What happens"], [
    ["Weekly", "Pipeline review with each hiring manager; risks and next steps"],
    ["Fortnightly", "Market insight note: talent moves, pay trends, competitor hiring"],
    ["Monthly", "Programme report to TritonExec and client TA leadership"],
    ["Quarterly", "Workforce planning input for the next wave of roles"],
 ])
 + table(["KPI", "Target to agree"], [
    ["Time to first shortlist", "Within 2–3 weeks of intake"],
    ["Shortlist yes-rate", "At least 3 in 5 candidates progressed"],
    ["Offer-accept", "90%+"],
    ["Diversity of shortlists", "In line with or above the talent pool"],
    ["Hiring manager satisfaction", "Measured after every hire"],
 ])))

S.append(("Business development capability", p("The mandate is delivery-led, and excellent delivery is the strongest route to growing the account.")
 + ul(["Identify adjacent leadership needs inside the client: new regions, practices and acquisitions",
       "Use market intelligence to open conversations on new mandates with client leadership",
       "Feed qualified referrals and leads to TritonExec partners"])))

S.append(("First 90-day plan", table(["When", "What I deliver"], [
    ["Days 1–30", "Learn the client, the CHO process and the hiring bar; intake for each Europe role; first calibration slates"],
    ["Days 31–60", "Full Europe talent map and hub view; outreach live; first shortlists; weekly reviews running"],
    ["Days 61–90", "First offers; AI-assisted workflow measured; insight note shared with TritonExec leadership"],
 ])))

S.append(("Summary of fit", cards([
    ("Senior GTM executive search", "15+ years appointing commercial leaders up to CRO, CCO and VP of Sales, entirely by direct approach."),
    ("Pan-European reach", "Searches delivered across the UK &amp; Ireland, DACH, France, the Netherlands and Southern Europe."),
    ("Built and led firms", "Co-founded a PE-backed recruitment business, pitched face to face to James Caan, and founded and grew another to 11 people."),
    ("Trusted by demanding stakeholders", "Evidence-led partnership with VPs of Sales and Managing Directors, as on the Ichthys LNG project."),
    ("Candidates who accept", "90–95% offer-accept by targeting proven leaders ready for a bigger remit."),
    ("Agentic AI builder", "Built PeachBox. and H.E.L.I.O.S.; Google AI, Cloud and Cybersecurity certified."),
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
