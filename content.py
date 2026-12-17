# Talentful case study: Principal GTM Recruiter. Used by app.py (Streamlit) and build_preview.py.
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
.cs .btrack { background:#161616 !important; } .cs .bfill { background:linear-gradient(90deg,#8A6418,#BF953F,#FCF6BA) !important; } .cs .brow { color:#E5E4E2; }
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

CSS = CSS + " .cs .banner{padding-right:380px !important;} @media (max-width:1050px){ .cs .banner{padding-right:24px !important;} .cs .orbs{position:relative !important; right:auto !important; top:auto !important; margin:0 auto 10px !important; display:block !important; width:100% !important; max-width:320px !important; height:auto !important;} .cs .orbs svg{width:100% !important; height:auto !important;} }"

def stats(items):
    return '<div class="stats">' + "".join(
        f'<div class="stat"><div class="sv">{v}</div><div class="sl">{l}</div><div class="ss">{s}</div></div>' for v, l, s in items) + "</div>"

BANNER = (
    '<div class="banner">' + ORBS +
    '<span class="tag">Prepared for QAD | Redzone · Global Go-to-Market Talent Acquisition Partner</span><br>'
    '<span class="tag ctag">SaaS sales &amp; leadership hiring · Americas, EMEA &amp; APAC · 50–60 hires a year</span>'
    '<div class="btitle"><span class="pl">Building QAD | Redzone\'s</span> global <span class="co">GTM hiring engine</span></div>'
    '<div class="bsub">A delivery plan for the role: how I would partner with QAD | Redzone\'s new commercial leaders, hire 50–60 go-to-market people a year across the Americas and EMEA, and build a consistent, repeatable hiring process without slowing the hires that are needed now</div>'
    '<div class="by"><b>Adam Baig</b> · Global GTM Talent Acquisition · London · '
    '<a href="https://www.linkedin.com/in/adambaiguk">LinkedIn</a> · <a href="https://github.com/SkynetAI-Labs">GitHub</a> · <a href="https://peachbox-demo.streamlit.app">PeachBox. demo</a></div>'
    '</div><div class="stripe"></div>')

KPIS = '<div class="kpis">' + "".join(
    f'<div class="kpi"><div class="v">{v}</div><div class="l">{l}</div></div>' for v, l in [
        ("120+", "GTM hires, SDRs to CROs"), ("90–95%", "Offers accepted"),
        ("10–15", "Live searches run at once"), ("US · UK · Europe", "Hiring across the Americas and EMEA")]) + "</div>"

S = []

S.append(("Executive summary", p("QAD | Redzone has rebuilt much of its commercial leadership in the last 18 months and is investing to grow ERP, Redzone and Champion AI across the Americas, EMEA and APAC. Those leaders now need sellers, solutions consultants and sales managers quickly, and in a consistent way. This plan shows how I would deliver 50–60 go-to-market hires a year as a hands-on partner to senior, US-based stakeholders, while building a hiring engine that gets faster and better every quarter.")
 + cards([
    ("What QAD | Redzone needs", "SaaS sales talent and sales leaders who can sell ERP, connected workforce and AI to mid-market and enterprise manufacturers, hired at pace across regions."),
    ("Why it is hard", "Good manufacturing-software sellers are scarce, the rivals that train them are well known to every recruiter, and senior US leaders want quality without slow processes."),
    ("How I would deliver", "Direct sourcing from my own network, a managed list of third-party agencies for senior and hard-to-fill roles, one consistent process with scorecards, and a clear rhythm with every senior stakeholder from the CEO to each hiring manager."),
 ])
 + stats([
    ("Days 1–30", "Intake and quick wins", "Priorities agreed with each GM; first priority roles shortlisted"),
    ("Days 31–60", "One process", "Scorecards, interview kits and reporting live across regions"),
    ("Days 61–90", "Engine running", "Steady flow of offers; talent pools for the next wave"),
    ("Every week", "Leader update", "Pipeline, risks and decisions on one page"),
 ])))

S.append(("The brief and how this plan responds", table(["What the role asks for", "How this plan delivers it", "Section"], [
    ["Lead global GTM recruitment, focused on SaaS sales and leadership", "One talent acquisition operating model, role scorecards and a tech-focused target map", "§§[My talent acquisition operating model|What great looks like: role scorecards|Where the talent is: competitor and target map]"],
    ["50–60 hires a year across regions", "A volume hiring engine: hire mix, funnel maths, group hiring and assessment days, plus a capacity plan", "§§[Volume hiring engine: 50–60 GTM hires a year|Capacity plan: delivering 50–60 hires a year]"],
    ["Build trusted relationships with senior stakeholders and challenge briefs", "Workforce planning, a detailed intake, a meeting rhythm with each US and EMEA leader, push-back scripts and a day-to-day playbook", "§§[Workforce planning with leaders and finance|The intake meeting: setting up every search to succeed|Partnering with senior, US-based stakeholders|Stakeholder management in practice: the day-to-day]"],
    ["Direct sourcing plus specialist search partners", "A sourcing playbook with search strings, PeachBox. in the workflow, and a managed agency model with release rules and scorecards", "§§[Sourcing playbook: direct first|PeachBox. in my sourcing workflow|Third-party agencies and specialist search partners]"],
    ["Consistent hiring processes that improve quality and candidate experience", "Screening guides, interview design, scoring, debriefs, references, offers and candidate care standards", "§§[Recruiter screen: 30 minutes that save hours|Interview design: consistent, fair and fast|Debrief and decision|Candidate experience standards]"],
    ["Shape a stronger internal recruitment engine without slowing hiring", "ATS and reporting, onboarding and quality of hire, a 90-day plan and a 12-month roadmap", "§§[ATS, data and reporting|First 90 days|Building the internal recruitment engine]"],
    ["Credibility with US stakeholders; experience across the Americas", "Regional plan, US working hours, a worked Chicago hire and interview preparation", "§§[Regional delivery plan|Worked example: hiring an ERP Account Executive in Chicago|Interview preparation: questions I expect and my answers]"],
 ])))

S.append(("What you'll bring: my evidence", table(["They ask for", "My evidence", "How I would show it in interview"], [
    ["A track record of leading global GTM hiring in a scaling SaaS technology business; AI exposure valuable", "120+ GTM hires across the UK, Europe and the US for technology companies, from industrial technology to software, including two fast-growing scale-ups, one PE-backed; often embedded in client teams as their dedicated recruiter; my own AI sourcing assistant and Google AI certificate", "Two stories: building a full sales team from scratch, and an embedded campaign where I owned every hire"],
    ["Strong knowledge of commercial hiring and the SaaS sales motion", "Hired every seat in the motion: BDRs and SDRs, AEs, Solutions Engineers, Customer Success, RevOps and sales leaders up to CRO", "Walk through what separates a great AE from an average one, with the evidence I look for (section §[The SaaS sales motion and what it means for hiring])"],
    ["Credibility with senior, US-based stakeholders and the confidence to push back", "Trusted partner to VPs of Sales and Managing Directors at almost every client, including US hiring", "A real example of challenging a brief with market data and the result"],
    ["Balance hands-on delivery with improving hiring processes", "Ran 10–15 live searches while growing two recruitment teams from 1 to 11 and 3 to about 23, hiring and training every consultant", "Show the process in this plan and how it runs alongside live delivery"],
    ["Experience across regions, including the Americas", "Hired across the US, UK and Europe; around 170 people mobilised onto international projects in one campaign", "Explain how I cover US time zones from London (section §[Regional delivery plan])"],
 ])))

S.append(("Who QAD | Redzone is", p("QAD was founded in 1979 by Pamela Lopker to build ERP software for manufacturers, and today serves customers in more than 100 countries. Thoma Bravo took the company private in 2021 in a deal worth about $2 billion. In February 2023 QAD bought Redzone, the Miami-based connected workforce platform, for about $1 billion, its largest acquisition to date.")
 + stats([
    ("1979", "Founded", "Santa Barbara, California; now based in Miami"),
    ("1,700+", "Employees", "Across 100+ countries, per QAD careers"),
    ("7,000+", "Customer sites", "Strongest in automotive, life sciences and consumer goods"),
    ("Thoma Bravo", "Owner", "Private equity owned since 2021"),
 ])
 + table(["Pillar", "What it does", "What it means for hiring"], [
    ["QAD Adaptive ERP", "Cloud ERP and supply chain software for mid-market manufacturers", "Experienced ERP Account Executives and solutions consultants who sell long, consultative deals"],
    ["Redzone", "Connected workforce platform used on the factory floor", "Sellers who can win plant leaders and operations teams, and show fast results"],
    ["Champion AI", "Agentic AI across the platform, launched with AWS; strengthened by the Kavida.ai acquisition in November 2025", "Sellers and solutions people who can talk about AI in plain business terms"],
 ])
 + note("Sources: QAD and Redzone press releases, Thoma Bravo, Business Wire, Constellation Research, QAD careers page. Built on public information only.")))

S.append(("The GTM organisation I would be hiring for", p("QAD | Redzone has put new leaders in charge of revenue in every region. Each of them will need a team, which is where most of the 50–60 hires will come from.")
 + table(["Leader", "Remit", "Appointed"], [
    ["Sanjay Brahmawar, CEO", "Led Software AG's move to a SaaS and subscription business", "Current"],
    ["Ahmad Salama", "GM Redzone, EMEA and APJ", "July 2025"],
    ["Ken Fisher", "President, Redzone", "July 2025"],
    ["Sania Khan", "GM ERP, EMEA and APAC", "April 2026"],
    ["Rowan Scranage", "GM ERP, Americas: revenue growth, market expansion and operations", "April 2026"],
    ["Amit Sharma", "President, Manufacturing ERP", "Current"],
 ])
 + charts(
    chart("Illustrative mix of 50–60 GTM hires a year", donut([("Sales (AEs, new business)", 24), ("Solutions consultants", 12), ("BDRs / SDRs", 12), ("CS, partners and leaders", 10)], "~58", "hires a year"), "Planning assumption for discussion, to be agreed with the GMs"),
    chart("Illustrative split by region", hbar([("Americas", 28), ("EMEA", 22), ("APAC", 8, True)], suffix=""), "Planning assumption for discussion"))
 + note("The mix and regional split are planning assumptions to test with each GM in the first two weeks, not QAD figures.")))

S.append(("The SaaS sales motion and what it means for hiring", flow(["Marketing lead", "BDR / SDR", "Account Executive", "Solutions Consultant", "Close", "Customer Success", "Renewal and expansion"])
 + table(["Seat", "What they own", "Metrics that prove it", "Where QAD | Redzone needs them"], [
    ["BDR / SDR", "First conversations and qualified meetings", "Meetings booked, pipeline created, conversion to opportunity", "Feeding new ERP and Redzone AEs in every region"],
    ["Account Executive", "Winning new customers", "Quota attainment, deal size, win rate, sales cycle", "Mid-market ERP and Redzone new business"],
    ["Solutions Consultant", "The technical and value case", "Technical wins, demo-to-close rate, business cases", "Complex ERP deals and Champion AI use cases"],
    ["Customer Success", "Adoption, renewal and growth", "Net retention, expansion, health scores", "Growing the 7,000+ customer sites"],
    ["Partner Manager", "Sales through partners and alliances", "Partner-sourced pipeline and revenue", "AWS, TCS and implementation partners"],
    ["Sales leader", "Team, forecast and territory", "Team attainment, hiring, forecast accuracy", "New regional teams under the new GMs"],
 ])
 + cards([
    ("Land and expand", "QAD | Redzone can land with ERP or Redzone and expand across the platform. Sellers who have grown accounts over time are worth more here."),
    ("Mid-market and enterprise", "Mid-market deals need pace and many deals a year; enterprise deals need patience and stakeholder control. Each scorecard reflects which one the role is."),
    ("PE pace", "Thoma Bravo ownership means clear targets and fast decisions. I screen for people who thrive on accountability."),
 ])))

S.append(("My talent acquisition operating model", p("Every GTM hire at QAD | Redzone would follow the same lifecycle, with a clear owner and a time standard at each step. This is what makes hiring repeatable across regions and quick to scale.")
 + flow(["Workforce plan", "Intake", "Sourcing", "Screen", "Interviews", "Debrief", "Offer", "Onboard", "Review"])
 + table(["Stage", "What happens", "Owner", "Time standard"], [
    ["1. Workforce plan", "Headcount agreed by role, region and quarter, with budget approved", "GM with Finance; TA facilitates", "Quarterly, refreshed monthly"],
    ["2. Intake", "Role brief, scorecard, interview plan, salary range and target companies agreed", "Hiring manager and TA", "Within 2 working days of approval"],
    ["3. Sourcing", "Direct approaches, referrals, talent pools and applicants; partners where agreed", "TA", "First shortlist in 10 working days"],
    ["4. Recruiter screen", "Motivation, track record, pay, notice, right to work and location", "TA", "Within 48 hours of interest"],
    ["5. Interviews", "Structured stages with scorecards and role exercises", "Hiring manager and panel", "Whole process in 3–4 weeks"],
    ["6. Debrief and decision", "Scorecards in first, then a short debrief and a clear yes or no", "Hiring manager decides; TA runs it", "Within 24 hours of the last interview"],
    ["7. Offer", "Pre-close, approval, verbal offer, written offer, counter-offer plan", "TA with hiring manager", "Offer made within 48 hours of approval"],
    ["8. Onboard", "Pre-boarding, day one, 30-60-90 day check-ins", "Hiring manager, HR and TA", "Weekly contact until start"],
    ["9. Review", "Ramp and retention tracked; lessons fed into the next intake", "TA with hiring manager", "At 90 days and 12 months"],
 ])))

S.append(("Workforce planning with leaders and finance", p("Fast hiring starts before a role is opened. I would sit with each GM and with Finance to turn revenue targets into a clear hiring plan, so recruitment is ready before the need becomes urgent.")
 + table(["Step", "What I would do", "Output"], [
    ["1. Start from the number", "Work back from each region's revenue target: how many quota-carrying sellers, solutions consultants and BDRs it needs, and when", "Required headcount by quarter"],
    ["2. Allow for ramp and attrition", "Build in time to productivity for new AEs and expected leavers, so seats are filled early enough to make the number", "Start dates that match the revenue plan"],
    ["3. Prioritise", "Rank every role by revenue impact and urgency, agreed with the GM", "A priority list: P1 revenue-critical, P2 growth, P3 future"],
    ["4. Approve once", "One approval flow for headcount and salary range, so roles open with budget signed off", "Approved requisitions, ready to brief"],
    ["5. Review monthly", "Check progress against the plan, move priorities and flag risks to the targets", "Monthly hiring plan update"],
 ])
 + cards([
    ("Priority 1", "Revenue-critical: quota-carrying AEs and solutions consultants in territories with pipeline waiting. Worked daily."),
    ("Priority 2", "Team growth: BDRs, Customer Success and partner roles that support next quarter's number. Worked weekly."),
    ("Priority 3", "Future pipeline: leaders and roles for new markets. Talent pools built ahead of approval."),
 ])))

S.append(("The intake meeting: setting up every search to succeed", p("Most slow hires fail at intake. I would run a structured 30–45 minute intake for every role, write it up the same day and get the hiring manager's sign-off before sourcing starts.")
 + table(["Intake question", "Why I ask it"], [
    ["What must this person achieve in their first 6 and 12 months?", "Turns the job description into outcomes I can screen against"],
    ["Who has been most successful in this role, and why?", "Gives a real benchmark profile to search from"],
    ["What are the three true must-haves? What is nice to have?", "Stops briefs being filtered down to nobody"],
    ["Which territory, segment and product: ERP, Redzone or Champion AI?", "Shapes the target companies and the pitch"],
    ["Deal size, sales cycle and buyer: who signs?", "Tells me which sellers will ramp fastest"],
    ["Base, OTE, split and flexibility on the range?", "Avoids losing candidates at offer stage"],
    ["Location, travel and remote rules?", "Defines the market I can search"],
    ["Who interviews, in what order, and what does each person test?", "Builds the interview plan before the first candidate"],
    ["Which companies should we target, and which are off-limits?", "Sets the market map and protects customer and partner relationships"],
    ["What would make you reject a strong candidate?", "Surfaces hidden criteria early"],
    ["How fast can you give feedback and make decisions?", "Agrees the service levels both ways"],
    ["What do we tell candidates about why this is a great move?", "Gives me the selling story for outreach"],
 ])
 + cards([
    ("The role brief", "One page: outcomes, must-haves, nice-to-haves, salary range, territory, interview plan, target companies and timeline. Signed off by the hiring manager."),
    ("Calibration profiles", "Within 3 days I share 3–5 real profiles from the market. The hiring manager tells me what is right and wrong before I go wide."),
    ("Market reality check", "If the brief is too narrow or the pay is below market, I show the data at intake, not three weeks later."),
 ])))

S.append(("Partnering with senior, US-based stakeholders", p("This role lives or dies on trust with senior commercial leaders. I would set a clear rhythm with each one, make their time count, and be confident to challenge when the data says so.")
 + table(["Stakeholder", "What they need from TA", "How I would work with them"], [
    ["CEO and leadership team", "The right leaders hired fast to hit the growth plan", "Quarterly hiring review; senior hires run as confidential searches with regular updates"],
    ["Chief People Officer", "A consistent, fair, well-run hiring function and controlled cost", "Monthly review of the plan, spend and process; aligned on policy and employer brand"],
    ["GMs and regional sales leaders (Americas, EMEA, APAC)", "Quota-carrying sellers in seat on time", "Weekly 1:1, intake for every role, shortlists in 10 working days, a clear view of every search"],
    ["Hiring managers (sales managers, solutions and CS leaders)", "Strong shortlists, prepared candidates, little admin", "Calibration profiles, interview kits, 24-hour debriefs"],
    ["Finance", "Headcount and pay within budget", "Approved requisitions only; offers outside range sent with a clear business case"],
    ["HR business partners and legal", "Compliant offers and contracts in each country", "Early sight of offers, notice terms and restrictive covenants"],
    ["Marketing", "A consistent employer brand", "Job ads, careers content and stories from top sellers"],
    ["Third-party search partners", "Clear briefs, fast feedback and fair terms", "Managed through the preferred supplier model in section §[Third-party agencies and specialist search partners]"],
 ])
 + table(["Meeting", "Who", "When", "Purpose"], [
    ["Weekly 1:1", "Each GM or regional sales leader", "30 minutes; US leaders at 2–4pm UK time", "Pipeline by role, decisions needed, risks"],
    ["Weekly written update", "All hiring managers", "Every Friday", "One page: stage counts, time open, next steps"],
    ["Monthly hiring review", "GMs and Chief People Officer", "60 minutes", "Progress against the plan, agency spend, priorities"],
    ["Quarterly business review", "Leadership team", "90 minutes", "Hiring results, quality of hire, plan for the next quarter"],
 ])
 + table(["Situation", "How I would push back"], [
    ["The brief asks for a unicorn", "Show how many people actually fit, then offer two options: widen one criterion or raise the pay"],
    ["Pay is below market", "Share what comparable roles pay and what candidates have turned down, with a recommended range"],
    ["Feedback is slow", "Show the candidates lost to delay and agree a 24-hour standard; escalate politely if it slips"],
    ["A leader wants to skip the process for a favourite", "Keep the same scorecard and stages, and move fast; consistency protects the hire and the leader"],
    ["Too many interviews", "Map what each stage tests; remove repeats so the process stays at 4–5 steps"],
 ])
 + table(["Decision", "Hiring manager", "TA (me)", "GM / Finance", "HR"], [
    ["Open a role and set the range", "Proposes", "Advises on market", "Approves", "Consulted"],
    ["Scorecard and interview plan", "Owns", "Designs and runs", "Informed", "Consulted"],
    ["Shortlist", "Approves", "Owns", "Informed", "-"],
    ["Hire or no hire", "Decides", "Recommends", "Informed", "-"],
    ["Offer terms", "Agrees", "Negotiates", "Approves if outside range", "Prepares contract"],
 ])
 + note("Responsibility split for discussion with QAD | Redzone leadership.")))

S.append(("What great looks like: role scorecards", table(["Role", "Must-haves", "Competencies tested", "Evidence I look for"], [
    ["Account Executive, ERP (mid-market)", "Sold ERP or complex business software; long, multi-stakeholder deals", "Discovery, business case, deal control, forecasting", "Quota attainment over 2–3 years, deal sizes, named wins with operations and finance buyers"],
    ["Account Executive, Redzone", "New-business SaaS to operations leaders", "Prospecting, value selling, speed to close", "New logos won, sales cycle length, customer results used in selling"],
    ["Solutions Consultant / Value Engineer", "Process knowledge in manufacturing or supply chain; strong demos", "Demo storytelling, technical depth, ROI cases", "Technical wins, business cases built, feedback from AEs they supported"],
    ["BDR / SDR", "Structured outbound, resilience, curiosity", "Research, messaging, objection handling", "Meetings booked and converted, promotion path, coachability"],
    ["Customer Success Manager", "Retention and expansion in B2B SaaS", "Account planning, adoption, renewals", "Net retention of their book, expansions led, escalations handled"],
    ["Regional Sales Director / VP", "Built and led SaaS sales teams", "Hiring, coaching, forecast accuracy, strategy", "Teams built and promoted, targets hit as a team, territory growth"],
 ])))

S.append(("Where the talent is: competitor and target map", table(["Tier", "Companies", "Titles to approach", "How to approach"], [
    ["1. ERP and business software rivals", "Epicor, Infor, IFS, SAP (mid-market), Oracle NetSuite, Microsoft Dynamics partners, Plex, SYSPRO, Aptean, Acumatica", "Account Executives, Regional Sales Directors, Solutions Consultants, Value Engineers", "Confidential, one-to-one; lead with Champion AI and a modern, AI-first story"],
    ["2. AI and data SaaS", "AI-native software companies, data and analytics platforms, cloud partners' sales teams", "Enterprise AEs, AI solutions consultants, sales engineers", "Lead with Champion AI, the AWS partnership and a real AI product in market"],
    ["3. Enterprise SaaS", "Large and scaling SaaS vendors selling to operations, finance and IT buyers", "AEs, Customer Success, sales managers ready for a step up", "Bigger territory, AI-first product, global company backed by Thoma Bravo"],
    ["4. Supply chain and frontline SaaS", "Supply chain planning, procurement and connected workforce software companies", "AEs and solutions consultants for Redzone and procurement", "Link to Redzone's category leadership and the Kavida.ai procurement agents"],
    ["5. SaaS training grounds", "SaaS vendors known for structured SDR and AE academies", "BDRs ready for AE, AEs ready for team lead", "A clear career step in a growing sales organisation"],
 ])
 + note("Off-limits check before any approach: QAD | Redzone customers, implementation and channel partners (including AWS and TCS), and any companies agreed with the leadership team.")))

S.append(("Sourcing playbook: direct first", p("Every search starts with a market map, then a direct approach. These are the steps and the kind of searches I would run.")
 + table(["Step", "What I do"], [
    ["1. Map the market", "List target companies by tier, the teams inside them and the people in each role"],
    ["2. Search the work, not the title", "Search outcomes and skills, so people with different job titles but the right experience appear"],
    ["3. Check internal sources first", "Past applicants, silver medallists, talent pools and employee referrals"],
    ["4. Approach directly", "Short, specific messages on LinkedIn and email, with three follow-ups across channels"],
    ["5. Ask for referrals", "Every no becomes a referral request, so strong people introduce strong people"],
    ["6. Track everything", "Every approach logged in the ATS the same day, so reporting is accurate"],
 ])
 + code("Example search · ERP Account Executive (mid-market, US)", '("account executive" OR "account manager" OR "sales executive" OR "regional sales manager")<br>AND (ERP OR "enterprise resource planning" OR "supply chain" OR MES)<br>AND (manufacturing OR "discrete manufacturing" OR "process manufacturing")<br>AND (quota OR "new business" OR "new logo")')
 + code("Example search · Solutions Consultant", '("solutions consultant" OR "presales" OR "pre-sales" OR "sales engineer" OR "value engineer")<br>AND (ERP OR "supply chain" OR "manufacturing software")<br>AND (demo OR "proof of concept" OR "business case")')
 + code("Example search · BDR ready to step up", '("business development representative" OR "sales development representative" OR BDR OR SDR)<br>AND (SaaS OR software) AND (promoted OR "top performer" OR "president\'s club")')
 + cards([
    ("Diverse shortlists", "I search wide on purpose, so every shortlist includes strong people from different backgrounds and routes into sales."),
    ("Talent pools", "Strong people who say not now stay warm, with a check-in every quarter. Repeat roles get faster every time."),
 ], "two")))

S.append(("Regional delivery plan", table(["Region", "Talent hubs", "Focus roles", "How I would cover it"], [
    ["Americas", "Miami, Chicago, Detroit, Atlanta, Dallas and remote across the US", "ERP and Redzone AEs, solutions consultants, sales leaders", "UK afternoons overlap US mornings; I would hold US intakes and debriefs daily from 2pm UK time"],
    ["EMEA", "UK, Germany (Munich, Frankfurt), Netherlands, France, Nordics", "ERP AEs for mid-market manufacturing, Redzone sellers, partner managers", "Core hours; local market knowledge and language needs set at intake"],
    ["APAC", "Singapore, Australia and other regional hubs agreed with the GM", "Senior sellers and partner managers", "Fewer, senior roles; use a specialist search partner where the market is thin"],
 ])
 + flow(["Intake with GM", "Scorecard agreed", "Market map", "Direct approach", "Structured interviews", "Offer and close"])))

S.append(("Recruiter screen: 30 minutes that save hours", table(["Minutes", "Topic", "Example questions"], [
    ["0–5", "Context", "What made you open to a conversation? What would the next role need to give you?"],
    ["5–15", "Track record", "Walk me through your last two years against quota. Biggest deal: who was the buyer and how did you win it?"],
    ["15–20", "Fit for QAD | Redzone", "What do you know about selling to manufacturers? How do you explain AI to a non-technical buyer?"],
    ["20–25", "Practicalities", "Base and OTE now and expected; notice period; other processes; location and travel; right to work"],
    ["25–30", "Sell and next steps", "Why this role, this team and this product; what happens next and when"],
 ])
 + cards([
    ("Green flags", "Clear numbers they own, deals told with detail, curiosity about the customer, a real reason to move."),
    ("Red flags", "Vague attainment, only team results, no questions about the role, motivated only by money."),
    ("Write-up", "A short summary in the ATS against the scorecard, shared with the hiring manager within 24 hours."),
 ])))

S.append(("Interview design: consistent, fair and fast", table(["Role", "Stage 1", "Stage 2", "Stage 3", "Stage 4"], [
    ["Account Executive", "Recruiter screen", "Hiring manager: track record and deals", "Discovery and pitch role-play with a panel", "GM or leadership: values and long-term fit"],
    ["Solutions Consultant", "Recruiter screen", "Hiring manager: process knowledge", "Demo of a scenario to AE and solutions panel", "Leadership"],
    ["BDR / SDR", "Recruiter screen", "Hiring manager", "Outreach exercise: research and write 3 messages", "-"],
    ["Sales leader", "Recruiter screen", "GM: strategy and team building", "30-60-90 day plan presentation", "CEO or Chief People Officer"],
 ])
 + table(["Exercise", "Brief", "What we score"], [
    ["AE discovery role-play", "A 30-minute first meeting with a mid-market manufacturer's operations director, played by a panel member", "Questions asked, pain found, next step secured"],
    ["Solutions demo", "Show how QAD | Redzone solves a short scenario: late supplier orders and missed production targets", "Story, clarity, handling of technical questions"],
    ["BDR outreach task", "Research a target account and write three first messages to different buyers", "Research quality, relevance, brevity"],
    ["Leader 30-60-90 plan", "How they would take over a region in their first 90 days", "Priorities, hiring plan, realism"],
 ])
 + table(["Score", "Meaning"], [
    ["4 · Strong yes", "Clear evidence above the bar on this competency"],
    ["3 · Yes", "Meets the bar with good evidence"],
    ["2 · Leaning no", "Some evidence, but gaps that matter"],
    ["1 · No", "No evidence or clear concerns"],
 ])
 + note("Every interviewer scores each competency with evidence, submitted before the debrief. Short interviewer training covers good questions, scoring and avoiding bias.")))

S.append(("Debrief and decision", cards([
    ("Scores first", "All interviewers submit scorecards before the debrief, so the loudest voice does not decide."),
    ("15 minutes, same day", "A short debrief within 24 hours: evidence for and against, then a clear yes or no."),
    ("Clear decision rule", "The hiring manager decides. Any 1 · No must be discussed with evidence before an offer."),
    ("Fast feedback", "Every candidate hears the outcome within 48 hours, with useful feedback if they were unsuccessful."),
 ], "two")))

S.append(("References and checks", table(["Check", "How", "UK", "US"], [
    ["Performance references", "Two former managers, structured questions on results and how they work", "Taken before or after a conditional offer", "Usually before the final offer"],
    ["Right to work", "Checked before start", "Right to work check", "Form I-9 on or before day one"],
    ["Background checks", "Through QAD | Redzone's chosen provider and policy", "Basic checks as policy requires", "Background check with consent, as policy requires"],
    ["Notice and restrictions", "Asked at screen and confirmed at offer", "Typically 1–3 months; check restrictive covenants", "Often 2 weeks; check any non-solicit terms"],
 ])
 + note("Final checks follow QAD | Redzone's HR and legal policies in each country.")))

S.append(("Offer management and closing", table(["Step", "What I do"], [
    ["1. Test early", "Base, OTE, split, commission plan, equity or bonus expectations, notice and other offers, from the first call"],
    ["2. Benchmark", "Compare against salary data, recent offers and what candidates turn down, by role and region"],
    ["3. Pre-close", "Agree every term verbally: if the offer comes in at this base, OTE and start date, will you accept?"],
    ["4. Approve fast", "One approval route; outside-range offers go to the GM and Finance with a clear case"],
    ["5. Verbal, then written", "Hiring manager makes the call; written offer follows within 24 hours"],
    ["6. Counter-offer plan", "Before resignation, revisit their reasons for moving and how they will resign"],
    ["7. Keep warm", "Hiring manager call within 48 hours, team introductions and weekly contact until day one"],
 ])
 + cards([
    ("OTE explained clearly", "Every offer shows base, variable at target, how commission is paid and ramp support, so there are no surprises."),
    ("Regional differences", "UK notice periods are often 1–3 months, US often 2 weeks. Start dates and keep-warm plans are set for each."),
    ("Offer acceptance target", "90%+ offer acceptance, in line with my own track record of 90–95%."),
 ])))

S.append(("Candidate experience standards", table(["Moment", "Standard"], [
    ["After applying", "Acknowledged within 2 working days; decision within 10"],
    ["After a screen", "Next step or outcome within 48 hours"],
    ["Before each interview", "Who they will meet, how long, what is tested and how to prepare"],
    ["After each interview", "Outcome within 48 hours; feedback for finalists"],
    ["At offer", "A call from the hiring manager, then a clear written offer within 24 hours"],
    ["If unsuccessful", "A personal message for anyone who interviewed; kept in the talent pool if strong"],
 ])
 + note("A short candidate survey after each process tracks how we are doing by region.")))

S.append(("Third-party agencies and specialist search partners", p("Direct sourcing is the default, but some searches need a specialist. I would run third-party agencies as a managed supply chain: few partners, clear terms, proper briefs and measured results, so they add speed without adding cost or confusion.")
 + table(["Use an agency or search partner when…", "Keep it in-house when…"], [
    ["The role is senior (VP, regional leader) or confidential, such as a replacement", "It is a core AE, BDR, solutions or CS role in a market I know"],
    ["The market is thin, local or needs a specific language", "We already have a warm pipeline, talent pool or referral"],
    ["Several urgent roles open at once beyond capacity", "An internal move or rehire is possible"],
    ["A new country with no network yet", "The role repeats often, so building our own pool pays back"],
 ])
 + table(["Partner tier", "Used for", "Model"], [
    ["Retained executive search", "VP, regional GM and C-level hires", "Retained, staged fees; one firm per search; weekly updates"],
    ["Specialist contingent agencies", "Hard-to-fill sales, solutions and leadership roles in a region", "Contingency; 2–3 approved firms per region; time-boxed exclusivity"],
    ["RPO or contract recruiter", "Short hiring peaks, such as a new team or region launch", "Day rate or per-hire, managed under my process"],
 ])
 + table(["How I would manage agencies", "Detail"], [
    ["Preferred supplier list (PSL)", "Two or three specialists per region, chosen on quality, speed and market coverage; no unsolicited CVs accepted"],
    ["Agreed terms up front", "Fee level, rebate or guarantee period, payment terms, candidate ownership period and exclusivity, signed before work starts"],
    ["Proper briefing", "The same role brief, scorecard and salary range I use, plus a calibration call with the hiring manager"],
    ["One point of contact", "All agency CVs come through me, checked for duplicates against our ATS before the hiring manager sees them"],
    ["Service levels both ways", "Agency shortlist within agreed days; our feedback within 48 hours"],
    ["Quarterly reviews", "Shortlist time, interview-to-offer, offer acceptance, 12-month retention and cost per hire, by agency"],
    ["Cost control", "Agency spend reported monthly; spend falls as talent pools, referrals and direct sourcing grow"],
 ])
 + flow(["Select partners", "Agree terms", "Brief", "Calibrate with HM", "Submit via TA", "Feedback in 48h", "Quarterly review"])
 + table(["Release rule: a role goes to a partner when…", "Why"], [
    ["No qualified shortlist after 15 working days of direct sourcing", "The market is thinner than the map suggested, so speed matters more than fee"],
    ["The role is VP, regional GM or confidential", "Retained search from day one protects the incumbent and the brand"],
    ["We open in a new country with no network yet", "A local specialist knows the market, language and pay"],
    ["Live roles go above my capacity (around 15)", "A partner covers the peak, under my process, so quality holds"],
 ])
 + table(["Agency scorecard", "Target (for discussion)"], [
    ["Shortlist delivered", "Within 10 working days of the brief"],
    ["CV to interview rate", "50% or more"],
    ["Interview to offer rate", "25% or more"],
    ["Offer acceptance", "85% or more"],
    ["12-month retention of agency hires", "90% or more"],
    ["Duplicate or unsolicited submissions", "None"],
    ["Fee", "Within the agreed rate, no exceptions without approval"],
 ])
 + note("Why I can run this well: 15 years agency-side, so I know what makes an agency deliver, and I worked alongside many agencies on major multi-agency projects, splitting roles by specialism and coordinating shortlists so hiring managers never saw duplicates.")
 + cards([
    ("Fair to agencies", "Clear briefs and fast feedback get the best partners working on our roles first."),
    ("Fair to candidates", "Duplicate checks and clear ownership rules mean no candidate is submitted twice or caught in a fee dispute."),
    ("Fair to the budget", "Every agency hire is a choice, not a habit, and leaders see the cost each month."),
 ])))

S.append(("Capacity plan: delivering 50–60 hires a year", p("Fifty to sixty hires a year is about one to one and a quarter hires every week. This is how I would plan the work so it stays steady, not seasonal.")
 + table(["Measure", "Planning number"], [
    ["Hires a year", "50–60"],
    ["Live searches at any time", "12–15, prioritised weekly with the GMs"],
    ["Final-stage candidates per core hire", "Around 3–4"],
    ["Direct approaches per core hire", "Around 40–60, depending on the market"],
    ["Searches with a partner", "Around 5–8 a year, mainly senior and hard-to-fill roles"],
 ])
 + table(["My week", "Time"], [
    ["Sourcing and approaches for P1 roles", "Daily, mornings UK time"],
    ["Screens and candidate calls", "Daily"],
    ["US stakeholder 1:1s, intakes and debriefs", "Afternoons UK time"],
    ["Reporting and process improvement", "Friday"],
 ])
 + bars([("Priority 1: revenue-critical roles", 100, "Daily"), ("Priority 2: core team growth", 70, "Weekly"), ("Priority 3: future pipeline", 40, "Monthly")])
 + note("Planning numbers for discussion, based on my own delivery across 10–15 live searches at once.")))

S.append(("ATS, data and reporting", table(["Metric", "Definition", "Target (for discussion)"], [
    ["Time to shortlist", "Days from intake sign-off to first calibrated shortlist", "10 working days"],
    ["Time to hire", "Days from role opened to offer accepted", "30–45 days for core roles"],
    ["Offer acceptance", "Offers accepted divided by offers made", "90%+"],
    ["Source of hire", "Direct, referral, applicant, partner", "55%+ direct and referral"],
    ["Agency spend", "Fees per quarter and per hire", "Falling quarter on quarter"],
    ["Interview to offer", "Final interviews per offer", "3–4 to 1"],
    ["Quality of hire", "Ramp to quota and 12-month retention", "Tracked by role and region"],
    ["Candidate experience", "Survey score after each process", "Rising each quarter"],
 ])
 + cards([
    ("Clean ATS", "Clear stage definitions and same-day updates, so the data is right and leaders trust it."),
    ("One dashboard", "Every leader sees the same numbers for their region, every week."),
 ], "two")))

S.append(("Onboarding hand-off and quality of hire", table(["When", "What happens", "Owner"], [
    ["Offer accepted", "Welcome call, team introductions, pre-boarding plan", "Hiring manager and TA"],
    ["Notice period", "Weekly contact; product material and territory plan shared", "TA and hiring manager"],
    ["Day one", "Equipment, accounts and an onboarding schedule ready", "HR and IT"],
    ["Day 30", "Check-in with the new hire and the hiring manager", "TA"],
    ["Day 90", "Ramp review: pipeline, early wins, fit", "Hiring manager with TA"],
    ["Month 12", "Retention and performance review fed back into scorecards", "TA"],
 ])))

S.append(("First 90 days", table(["Period", "Focus", "Deliverables"], [
    ["Days 1–30", "Listen and deliver", "Meet each GM and regional leader; agree priorities; shortlists for the most urgent roles; review current agencies and spend"],
    ["Days 31–60", "One process", "Scorecards and interview kits for core roles; service levels agreed; weekly reporting live; preferred search partner list set"],
    ["Days 61–90", "Engine running", "Offers flowing in every region; talent pools for repeat roles; referral campaign launched; first quarterly hiring review with leadership"],
 ])))

S.append(("Building the internal recruitment engine", table(["Quarter", "What I would build", "Result"], [
    ["Q1", "Process, scorecards, reporting and partner list", "One way of hiring across regions"],
    ["Q2", "Talent pools for repeat roles (AEs, solutions consultants, BDRs)", "Faster shortlists; less agency use"],
    ["Q3", "Referral programme and employer brand stories from top sellers", "More warm candidates at lower cost"],
    ["Q4", "Hiring plan for next year built with finance and the GMs", "Hiring matched to revenue targets"],
 ])
 + note("If the function grows, the same playbook lets a future recruiter or coordinator deliver from week one.")))

S.append(("Worked example: hiring an ERP Account Executive in Chicago", table(["Week", "What happens"], [
    ["Week 1", "Intake with the Americas GM ERP; role brief and scorecard signed off; 5 calibration profiles shared and agreed; market map of 25 target companies"],
    ["Week 2", "60 direct approaches across ERP rivals and enterprise SaaS; referrals requested; 8 screens; first shortlist of 4 to the hiring manager"],
    ["Week 3", "Hiring manager interviews; 2 move to the discovery role-play; debrief the same day"],
    ["Week 4", "Leadership interview; references; pre-close on base, OTE and start date; offer approved and made"],
    ["Weeks 5–8", "Offer accepted; counter-offer handled; weekly contact; day one with territory plan ready"],
 ])
 + note("An illustrative timeline for a core role. Senior and specialist roles take longer and may use a search partner.")))

S.append(("AI-native recruiting for an AI-first company", cards([
    ("I use AI every day", "I built my own AI sourcing assistant to understand how these tools work. It turns a plain-English brief into scored candidate matches, and I check every shortlist myself."),
    ("I speak the product's language", "Google AI and Cloud certificates and 16 hands-on AI, cloud and DevSecOps labs mean I can talk credibly about Champion AI with candidates."),
    ("Faster, fairer screening", "AI helps me map markets and draft outreach; people make every decision. That balance matches QAD | Redzone's own message about people and AI."),
 ])))

S.append(("Candidate approach and sample outreach", letter("Sample first approach · Regional Sales Director, ERP, US Midwest",
    "Hi James,<br><br>I noticed you have led mid-market ERP sales in the Midwest for several years and recently took on a wider territory. I am working with a global manufacturing software company that is investing heavily in AI and building out its regional sales leadership in the Americas.<br><br>It is a chance to build and lead a team around a modern, AI-first product. Would you be open to a short, confidential call this week?<br><br>Best regards,<br>Adam")
 + note("First approaches never name the client. They only mention what is public about the candidate.")))

S.append(("Risks and how I would manage them", table(["Risk", "Mitigation"], [
    ["Many urgent roles at once across time zones", "Weekly priority list agreed with each GM; partners used for short spikes"],
    ["Briefs that are too narrow", "Market data at intake and a ready-to-step-up shortlist alongside proven candidates"],
    ["Slow decisions from busy leaders", "24-hour feedback standard and a weekly update that names the decisions needed"],
    ["Rising agency spend", "Preferred list with agreed fees; direct sourcing target tracked monthly"],
    ["Candidates who accept and then drop out", "Pre-close, counter-offer preparation and weekly contact through notice"],
 ])))

S.append(("Interview preparation: questions I expect and my answers", table(["Question", "My answer in short"], [
    ["How would you hire 50–60 people a year on your own?", "Prioritise weekly with each GM, source directly for core roles, use 2–3 specialist partners for senior and thin markets, and run one process so nothing is reinvented."],
    ["How do you handle a senior US leader who disagrees with you?", "Bring data: how many people fit, what they cost and who else is hiring them. Offer two options and let them decide. Respect their call, then deliver."],
    ["You have mostly worked agency-side. Why in-house?", "I have worked embedded inside client teams and owned whole hiring campaigns. In-house lets me build the process, not just fill roles, and see hires succeed long term."],
    ["What makes a great SaaS Account Executive?", "Consistent attainment over several years, real discovery skills, control of long deals and clear evidence of results, not just a famous logo."],
    ["How do you keep quality high at volume?", "Scorecards agreed at intake, structured interviews with exercises, scores before debriefs and a 90-day quality review."],
    ["How would you reduce agency spend?", "Direct sourcing as the default, talent pools for repeat roles, referrals, and a preferred partner list with agreed fees used only where it adds speed."],
    ["How do you use AI in recruiting?", "I built my own AI sourcing assistant. AI helps me map markets and draft outreach; I check every shortlist and people make every decision."],
    ["How would you hire a group of SDRs or AEs at once?", "One scorecard, a two-week sourcing sprint, batch screens, an assessment day with role-plays, offers in the same week and one start date with shared onboarding."],
    ["A hiring manager keeps changing the brief. What do you do?", "Pause sourcing, re-run a 20-minute intake, write the new brief down, get it signed off, and show what the change does to time and pay."],
    ["How do you decide when to use an agency?", "Clear release rules: senior or confidential roles, new countries, peaks above capacity, or no shortlist after 15 working days direct. Everything else stays in-house."],
    ["What would you do in your first 30 days?", "Meet every GM, agree priorities, deliver shortlists for the most urgent roles, review current agencies and spend, and start the process work."],
 ])))

S.append(("Summary of fit", cards([
    ("GTM hiring across regions", "120+ go-to-market hires across the UK, Europe and the US, from SDRs and AEs to VPs of Sales and CROs."),
    ("Stakeholder partnership", "Trusted hiring partner to VPs of Sales and Managing Directors, confident to challenge briefs with market data."),
    ("Direct sourcing", "Every hire came from pipelines I built myself through headhunting, mapping and referrals."),
    ("Delivery at pace", "10–15 live searches at once, 90–95% of offers accepted, and around 170 people mobilised onto international projects in one campaign."),
    ("Volume hiring", "Around 170 people hired onto international projects in one campaign, on top of 25–30 hires a year, plus SDR, BDR and graduate hiring."),
    ("Third-party agencies", "15 years agency-side and years working alongside other agencies on major projects, so I brief, manage and measure partners properly."),
    ("Scale-ups", "Helped scale two fast-growing businesses, one backed by Hamilton Bradshaw, James Caan's private equity firm."),
    ("Process builder", "Grew two recruitment teams from 1 to 11 and 3 to about 23, hiring and training every consultant."),
    ("Tech and SaaS hiring", "Recruited AEs, SDRs, Solutions Engineers, Customer Success and sales leaders for technology companies, plus software, AI and cloud engineers."),
    ("AI-native", "My own AI sourcing assistant, Google AI and Cloud certificates and 16 hands-on labs."),
    ("Ready now", "Based in London, on European time with daily overlap with the US, and available immediately."),
 ], "two")))

S.append(("Volume hiring engine: 50–60 GTM hires a year", p("Fifty to sixty hires a year cannot be run as fifty separate searches. Repeat roles such as SDRs, BDRs and Account Executives are hired in planned groups against one scorecard, while senior and niche roles run as individual searches. This is how I would build the engine so volume never costs quality.")
 + table(["Role group", "Hires a year (illustrative)", "How I would hire them"], [
    ["BDRs and SDRs", "14–18", "Quarterly groups by region, assessment days, shared start dates and onboarding"],
    ["Account Executives (ERP, Redzone, Champion AI)", "14–18", "Rolling direct search plus a mid-year group for new territories"],
    ["Solutions consultants and sales engineers", "6–8", "Individual searches with a demo stage; talent pool kept warm all year"],
    ["Customer Success and account management", "6–8", "Small groups aligned to customer growth and renewals"],
    ["Sales managers and regional leaders", "5–6", "Individual searches; retained partner for VP-level and confidential roles"],
    ["Total", "50–60", "Around 13–15 hires a quarter, planned with each GM"],
 ])
 + table(["Funnel for one quarter (about 14 hires)", "Conversion", "Number needed"], [
    ["Approaches, referrals and applicants", "-", "900–1,000"],
    ["Engaged and interested", "About 30%", "280"],
    ["Recruiter screens", "About 50%", "140"],
    ["Hiring manager interviews", "About 50%", "70"],
    ["Final stage", "About 60%", "42–45"],
    ["Offers", "About 35%", "15–16"],
    ["Hires (offers accepted)", "90%", "14"],
 ])
 + flow(["Group intake", "2-week sourcing sprint", "Batch screens", "Assessment day", "Panel day", "Offers same week", "One start date", "Shared onboarding"])
 + table(["Assessment day session", "What it tests", "Who scores"], [
    ["Outreach and cold call role-play (BDR / SDR)", "Resilience, curiosity, message quality", "Sales manager and a top BDR"],
    ["Discovery call role-play (AE)", "Questioning, qualification (MEDDPICC), control of the call", "Sales manager and TA"],
    ["Account plan exercise (AE)", "Commercial thinking for a mid-market manufacturer", "Regional leader"],
    ["Values and team interview", "Coachability, ownership, collaboration", "Hiring manager and a peer"],
 ])
 + table(["Weekly rhythm at volume", "What happens"], [
    ["Monday", "Priorities agreed with each GM; sourcing targets set for the week"],
    ["Tuesday to Wednesday", "Batch recruiter screens; shortlists sent the same day"],
    ["Thursday", "Panel or assessment days; scores in before the debrief"],
    ["Friday", "Offers, references and the one-page update to every leader"],
 ])
 + cards([
    ("Quality at volume", "Same scorecard for every candidate, calibration before each group, and scores submitted before anyone discusses a candidate."),
    ("Speed at volume", "Interview days booked in leaders' diaries in advance, so a strong candidate never waits for a slot."),
    ("Learning at volume", "90-day ramp and 12-month retention tracked by group, so each intake improves the next one."),
 ])
 + note("Illustrative hire mix and conversion rates for discussion; I would set them from QAD | Redzone's own data in the first 30 days.")))

S.append(("Stakeholder management in practice: the day-to-day", p("The meeting rhythm sets the frame; the real work is the day-to-day. These are the situations every TA partner meets with busy senior leaders, and how I would handle each one, the same day and if it continues.")
 + table(["Situation", "What I do the same day", "If it continues"], [
    ["Hiring manager goes quiet on feedback", "Message with the candidate at risk and a 10-minute slot to decide", "Raise in the weekly 1:1 with their GM, with candidates lost to delay"],
    ["The brief keeps changing", "Pause sourcing, run a 20-minute re-intake and write the new brief down for sign-off", "Show the GM what each change costs in time and pay"],
    ["Every shortlist is rejected", "Ask for the top two reasons per candidate and re-calibrate with a sample profile", "Run a calibration session with three real profiles and the GM"],
    ["Two leaders want different profiles", "Bring both into one call with the scorecard on screen and agree the must-haves", "The budget owner decides; I record it in the brief"],
    ["A leader wants to go straight to an agency", "Share the market map and a direct shortlist date; agree the release rule", "Release under the agency model, with terms and a duplicate check"],
    ["Offer is out of range and approval stalls", "Send the business case: market pay, candidate's alternatives, cost of waiting", "Escalate to Finance and the Chief People Officer within 24 hours"],
    ["A candidate complains about the process", "Call them, fix the issue and thank them", "Review the stage with the hiring manager; update the standard"],
 ])
 + flow(["Hiring manager", "GM / regional leader", "Chief People Officer", "Leadership hiring review"])
 + table(["I commit to (TA)", "I ask hiring managers to commit to"], [
    ["Intake within 2 working days of approval", "30–45 minutes for the intake, with the scorecard agreed"],
    ["First shortlist within 10 working days", "Feedback on every CV within 48 hours"],
    ["Prepared candidates and interview kits", "Interview slots held each week while a role is open"],
    ["A one-page update every Friday", "Scores submitted within 24 hours of each interview"],
    ["Honest market advice, even when it is unwelcome", "A clear yes or no at the debrief"],
 ])
 + table(["Time zone", "Overlap with London", "How I would use it"], [
    ["US East (New York, Miami)", "1pm–6pm UK", "1:1s, intakes and debriefs"],
    ["US Central (Chicago)", "2pm–6pm UK", "Debriefs and offer calls"],
    ["US West", "4pm–7pm UK", "Senior stakeholder calls, booked ahead"],
    ["EMEA", "Full working day", "Screens, sourcing and EMEA leaders"],
 ])
 + cards([
    ("New hiring managers", "A 30-minute 'how we hire' session and interview training before they run their first panel."),
    ("No surprises", "Risks are raised early in writing, with options, never at the debrief."),
    ("Trust through data", "Every push-back comes with numbers: how many people fit, what they cost and who else wants them."),
 ])))

PB = ("background:#0b0b0e;border-radius:12px;padding:16px 18px;color:#E8E8EE;font-family:'Helvetica Neue',Arial,sans-serif;margin:0.6rem 0 1rem;border:1px solid #2a2a33;")
def pb_panel():
    rows = [("A", "Account Executive · Mid-market ERP vendor · Chicago", "Hunter", 94),
            ("B", "Senior AE · Manufacturing SaaS · Milwaukee", "Hunter", 91),
            ("C", "AE · Supply chain software · Detroit", "Hunter", 88),
            ("D", "Regional AE · Business software · Minneapolis", "Farmer", 79)]
    r = "".join(f'<div style="display:flex;justify-content:space-between;align-items:center;background:#15151b;border:1px solid #26262f;border-radius:8px;padding:7px 10px;margin:5px 0;"><span><b style="color:#fff;">Candidate {a}</b> <span style="color:#a9a9b6;font-size:0.85rem;">{d}</span></span><span style="font-size:0.8rem;color:#7ee0a1;margin-left:8px;">{h}</span><b style="color:#FF9A84;font-size:1.1rem;margin-left:10px;">{s}</b></div>' for a, d, h, s in rows)
    return (f'<div style="{PB}">'
            '<div style="font-weight:800;font-size:1.3rem;color:#fff;">Peach<span style="background:linear-gradient(90deg,#FFB38A,#FF7A7A 45%,#E0479E);-webkit-background-clip:text;background-clip:text;color:transparent;">Box.</span> <span style="font-size:0.85rem;color:#a9a9b6;font-weight:600;">· Illustrative QAD | Redzone search · demo data</span></div>'
            '<div style="margin-top:10px;font-size:0.8rem;color:#a9a9b6;text-transform:uppercase;letter-spacing:0.05em;">Hiring manager brief</div>'
            '<div style="background:#15151b;border:1px solid #26262f;border-radius:8px;padding:9px 11px;margin:4px 0 10px;color:#E8E8EE;">Account Executive, ERP. Chicago or remote US Central. New-logo, mid-market manufacturers, 4+ years of quota attainment, long consultative deals.</div>'
            '<div style="font-size:0.85rem;color:#E8E8EE;margin-bottom:8px;"><b style="color:#FFB38A;">Criteria:</b> ERP or manufacturing SaaS · new business · quota evidence · structured discovery · US Central &nbsp; <b style="color:#FFB38A;">Weighting:</b> skills 40 · track record 30 · location 15 · availability 15</div>'
            '<div style="font-size:0.8rem;color:#a9a9b6;text-transform:uppercase;letter-spacing:0.05em;">Ranked shortlist</div>' + r +
            '<div style="font-size:0.8rem;color:#a9a9b6;text-transform:uppercase;letter-spacing:0.05em;margin-top:10px;">Outreach draft · needs my approval</div>'
            '<div style="background:#15151b;border:1px solid #26262f;border-radius:8px;padding:9px 11px;margin-top:4px;color:#E8E8EE;">Hi Candidate A, I noticed your move into mid-market ERP and your focus on manufacturers in the Midwest. I am hiring for a confidential AE role in that space and would value 15 minutes this week. <span style="color:#7ee0a1;font-weight:700;">· Approve</span> <span style="color:#a9a9b6;">· Edit</span></div>'
            '</div>')

S.append(("PeachBox. in my sourcing workflow", p('I built PeachBox., my own AI sourcing assistant, to understand how AI sourcing works under the hood and to speed up my own recruiting. At QAD | Redzone it would sit inside the sourcing stage: a hiring manager’s brief becomes weighted criteria, a ranked shortlist with the evidence behind each match, and outreach drafts that I approve before anything is sent. <a href="https://peachbox-demo.streamlit.app" target="_blank"><b>Watch the PeachBox. demo</b></a>.')
 + pb_panel()
 + table(["Stage", "How PeachBox. helps", "Human control"], [
    ["Intake", "Turns the brief into criteria and weightings to agree with the hiring manager", "Hiring manager signs off the criteria"],
    ["Market map", "Maps competitor sales teams by region, tenure and likelihood to move", "I check every company and title"],
    ["Shortlist", "Scores candidates on skills, track record, location and availability, with reasons", "I review every profile before it reaches a leader"],
    ["Outreach", "Drafts personal messages from each candidate's public background", "Nothing is sent without my approval"],
    ["Reporting", "Response and stage conversion by channel and market", "Used to adjust sourcing weekly"],
 ])
 + note("Illustrative screen with demo data; no real candidates shown. PeachBox. is my own tool, built for my recruiting, and used alongside the company's ATS and approved sourcing tools.")))

ORDER = ["Executive summary", "The brief and how this plan responds", "What you'll bring: my evidence",
 "My talent acquisition operating model", "Volume hiring engine: 50–60 GTM hires a year",
 "Partnering with senior, US-based stakeholders", "Stakeholder management in practice: the day-to-day",
 "Third-party agencies and specialist search partners",
 "Who QAD | Redzone is", "The GTM organisation I would be hiring for", "The SaaS sales motion and what it means for hiring",
 "Workforce planning with leaders and finance", "The intake meeting: setting up every search to succeed",
 "What great looks like: role scorecards", "Where the talent is: competitor and target map", "Sourcing playbook: direct first",
 "PeachBox. in my sourcing workflow", "Regional delivery plan", "Recruiter screen: 30 minutes that save hours",
 "Interview design: consistent, fair and fast", "Debrief and decision", "References and checks", "Offer management and closing",
 "Candidate experience standards", "Capacity plan: delivering 50–60 hires a year", "ATS, data and reporting",
 "Onboarding hand-off and quality of hire", "First 90 days", "Building the internal recruitment engine",
 "Worked example: hiring an ERP Account Executive in Chicago", "AI-native recruiting for an AI-first company",
 "Candidate approach and sample outreach", "Risks and how I would manage them",
 "Interview preparation: questions I expect and my answers", "Summary of fit"]
_d = dict(S)
assert len(_d) == len(S) == len(ORDER) and set(ORDER) == set(_d), (set(_d) ^ set(ORDER))
S = [(k, _d[k]) for k in ORDER]
_num = {k: i + 1 for i, k in enumerate(ORDER)}
import re as _re
def _refs(s):
    s = _re.sub(r"§§\[([^\]]+)\]", lambda m: ", ".join(f"{n:02d}" for n in sorted(_num[x] for x in m.group(1).split("|"))), s)
    return _re.sub(r"§\[([^\]]+)\]", lambda m: f"{_num[m.group(1)]:02d}", s)
S = [(k, _refs(v)) for k, v in S]

def nav():
    return '<div class="nav">' + "".join(
        f'<a href="#s{i+1}" class="c-{COLS[i % 4]}">{i+1:02d} {t}</a>' for i, (t, _) in enumerate(S)) + "</div>"

def block(i):
    t, body = S[i]
    return (f'<div class="block" id="s{i+1}"><div class="bh c-{COLS[i % 4]}">'
            f'<small>SECTION {i+1:02d}</small>{t}</div><div class="bb">{body}</div></div>')

FOOTER = ('<div class="footer">Prepared by Adam Baig for QAD | Redzone (Global Go-to-Market Talent Acquisition Partner) · London, UK · Built on public information only</div>')

def full_html():
    return BANNER + KPIS + nav() + "".join(block(i) for i in range(len(S))) + FOOTER
