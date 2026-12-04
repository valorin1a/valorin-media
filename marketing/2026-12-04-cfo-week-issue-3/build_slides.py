"""CFO Week issue 3 (traffic light theme): 7 carousel slides 1080x1350 and a Pinterest cover 1080x1620.
Run: python3 build_slides.py  (needs playwright + the preinstalled Chromium)."""
import base64, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
LOGO = base64.b64encode((HERE / '../studio/daily/valorin_logo.png').read_bytes()).decode()
NAVY, DEEP, GOLD, LGOLD, IVORY, RED, TEAL, BRONZE = '#13283E', '#0E1F32', '#B29A75', '#D8C49D', '#F5F2EA', '#C0392B', '#1F7A70', '#9A6A12'
GREEN, AMBER = '#1F7A4D', '#B7791F'
TAGC = {'TAX': NAVY, 'CASH': TEAL, 'E-INVOICING': BRONZE, 'BANKING': '#46628A', 'ACCOUNTING': '#5B4B7A'}
COMPLY = ('General information only, not legal or tax advice. Valorin is an independent advisory firm, '
          'not affiliated with the FTA or MoF.')

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:HPX;background:#fff;font-family:Roboto;color:{NAVY};position:relative;overflow:hidden}}
.c{{font-stretch:75%}}
.hd{{height:150px;display:flex;align-items:center;justify-content:space-between;padding:0 44px;border-bottom:5px solid {GOLD}}}
.hd img{{height:68px}}
.hd .r{{text-align:right}} .hd .t{{font-stretch:75%;font-weight:700;font-size:38px}} .hd .s{{font-size:23px;color:{GOLD};margin-top:6px}}
.main{{position:absolute;top:155px;left:0;right:0;bottom:150px;background:{IVORY};padding:40px 64px 0}}
.kick{{font-stretch:75%;font-weight:700;font-size:32px;color:{BRONZE};letter-spacing:1px;display:flex;align-items:center;gap:16px}}
.tag{{font-stretch:75%;font-weight:700;font-size:26px;color:#fff;border-radius:30px;padding:6px 20px}}
h1{{font-stretch:75%;font-weight:700;font-size:72px;line-height:1.04;margin:18px 0 0}}
h1 em{{font-style:normal;color:{RED}}}
.body{{font-size:34px;line-height:1.32;margin-top:22px}}
.item{{font-size:33px;line-height:1.3;margin-top:22px;padding-left:22px;border-left:6px solid {GOLD}}}
.item b{{font-stretch:75%;font-size:35px}}
.link{{font-size:32px;color:{TEAL};font-weight:500;margin-top:26px}}
.src{{position:absolute;left:64px;right:64px;bottom:22px;font-size:22px;line-height:1.3;color:#5b6470}}
.week{{display:flex;gap:10px;margin-top:26px}}
.d{{flex:1;background:#fff;border:2px solid #e2dccd;border-radius:14px;text-align:center;padding:10px 0 12px;position:relative}}
.d .w{{font-stretch:75%;font-size:24px;color:#7a8290;font-weight:600}} .d .n{{font-stretch:75%;font-size:46px;font-weight:700;line-height:1.1}}
.d .m{{font-size:20px;color:#7a8290}}
.d.red{{border:5px solid {RED};box-shadow:0 0 0 4px #f6d7d3}} .d.red .n{{color:{RED}}}
.d.gold{{border:5px solid {GOLD};box-shadow:0 0 0 4px #efe6d6}} .d.gold .n{{color:{BRONZE}}}
.d.navy{{border:5px solid {NAVY}}}
.d.dim{{opacity:.45}}
.ft{{position:absolute;left:0;right:0;bottom:0;height:150px;background:{DEEP};text-align:center;color:#fff}}
.ft .tl{{color:{LGOLD};font-size:29px;padding-top:16px}} .ft .ct{{font-size:24px;margin-top:12px}}
.dots{{display:flex;gap:18px;justify-content:center;margin-top:14px}} .dots i{{width:14px;height:14px;border-radius:50%;background:#46566a}} .dots i.on{{background:{GOLD}}}
.row{{display:flex;gap:24px;align-items:flex-start;padding:18px 0;border-bottom:2px solid #e2dccd}}
.row .dt{{font-stretch:75%;font-weight:700;font-size:34px;width:300px;flex:none}}
.row .ev{{font-size:32px;line-height:1.25}}
.big{{font-stretch:75%;font-weight:800;font-size:200px;line-height:1;color:{NAVY};margin-top:10px}}
.wa{{background:{GOLD};border-radius:60px;text-align:center;font-stretch:75%;font-weight:700;font-size:60px;padding:22px 0;margin-top:30px;color:{NAVY}}}
.chips{{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:28px}}
.chips div{{text-align:center;font-stretch:75%;font-weight:700;font-size:40px;color:#fff;border-radius:44px;padding:16px 0}}
.band{{display:flex;gap:26px;background:#fff;border-radius:18px;margin-top:24px;overflow:hidden;border:2px solid #e2dccd}}
.band .s{{width:112px;flex:none;display:flex;align-items:center;justify-content:center;color:#fff;font-size:60px;font-weight:700}}
.band .x{{padding:20px 26px 22px 0;font-size:32px;line-height:1.3}} .band .x b{{display:block;font-stretch:75%;font-size:42px;line-height:1.1;margin-bottom:8px}}
.band .x .tag{{display:inline-block;font-size:22px;margin-bottom:10px;padding:3px 16px}}
.lights{{display:flex;gap:26px;margin-top:34px}} .lights div{{flex:1;border-radius:20px;color:#fff;text-align:center;font-stretch:75%;font-weight:700;font-size:44px;padding:30px 0}}
.pill{{display:inline-block;color:#fff;border-radius:12px;padding:8px 24px;font-stretch:75%;font-weight:700;font-size:34px}}
.legend{{font-size:24px;color:#5b6470;margin-top:14px}} .legend b{{display:inline-block;width:18px;height:18px;border-radius:50%;vertical-align:-2px;margin:0 6px 0 0}}
"""



ICON = {'g': (GREEN, '&#10003;'), 'a': (AMBER, '!'), 'r': (RED, '&#10005;'), 'n': ('#6B7683', '&#8226;')}

def band(c, tg, title, text):
    col, ic = ICON[c]
    t = f'<span class="tag" style="background:{TAGC[tg]}">{tg}</span>' if tg else ''
    return f'<div class="band"><div class="s" style="background:{col}">{ic}</div><div class="x">{t}<b>{title}</b>{text}</div></div>'

def page(i, inner, src='', h=1350, n=7):
    dots = ''.join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, n + 1)) if n else ''
    s = f'<div class="src">{src}</div>' if src else ''
    return (f'<html><head><meta charset="utf-8"><style>{CSS.replace("HPX", str(h) + "px")}</style></head><body>'
            f'<div class="hd"><img src="data:image/png;base64,{LOGO}"><div class="r"><div class="t">The CFO Week</div>'
            f'<div class="s">Issue 3 · 4 Dec 2026</div></div></div>'
            f'<div class="main">{inner}{s}</div>'
            f'<div class="ft"><div class="tl">Finance with Integrity. Growth with Insight.</div>'
            f'<div class="ct">Dubai, UAE · www.valorin.ae · advisory@valorin.ae · 058-2754282</div>'
            f'<div class="dots">{dots}</div></div></body></html>')

def kick(color, text):
    return f'<div class="kick"><span class="pill" style="background:{color}">{text}</span></div>'

LIGHTS = f'<div class="lights"><div style="background:{GREEN}">DO</div><div style="background:{AMBER}">PLAN</div><div style="background:{RED}">AVOID</div></div>'
S = {}
S[1] = page(1, f"""<div class="kick">YOUR WEEK AS A TRAFFIC LIGHT</div>
<h1 style="font-size:92px">A 31 March year-end? <em>31 December</em> is closer than it looks.</h1>
<div class="body">Tax, e-invoicing, banking and the year-end close: what to do, plan and avoid.</div>
{LIGHTS}
<div class="kick" style="margin-top:44px;font-size:40px;color:{BRONZE}">Swipe &gt;</div>""",
    'Corporate tax date is our reading of the nine-month rule, unless the FTA sets another date. ' + COMPLY)

S[2] = page(2, kick('#6B7683', '1 · LAST WEEK · 27 NOV – 3 DEC') + """<h1>Two dates <em style="color:inherit">now behind us</em></h1>""" +
    band('n', 'TAX', 'Monday 30 Nov', 'Nine months from a 28 February 2026 period end pointed to this day for the corporate tax return and payment.') +
    band('n', 'CASH', '2 and 3 December', 'National Day holiday.') +
    '<div class="link">Missed something around either date? We can walk through it with you.</div>',
    'Sources: Federal Decree-Law No. 47 of 2022, Arts. 48 and 53 (nine months, unless the FTA sets another date; date is our calculation); u.ae, public holidays. ' + COMPLY)

S[3] = page(3, kick(GREEN, '2 · DO NEXT WEEK') + """<h1>Two things to <em style="color:#1F7A4D">start now</em></h1>""" +
    band('g', 'TAX', '31 March 2026 year-end?', 'Nine months points to 31 December 2026, unless the FTA sets another date. Close the figures and agree who files and who pays.') +
    band('g', 'E-INVOICING', 'Revenue AED 50m or more?', 'In-scope businesses go live on 1 January 2027. Test a standard invoice and a credit note from your own system.') +
    '<div class="link">We can work through either one with you.</div>',
    'Sources: Federal Decree-Law No. 47 of 2022, Arts. 48 and 53 (unless the FTA sets another date); Ministerial Decision No. 244 of 2025, as amended (MoF). Valorin is not an ASP. ' + COMPLY)

S[4] = page(4, kick(RED, '3 · AVOID NEXT WEEK') + """<h1>Two habits <em>that cost time</em></h1>""" +
    band('r', 'TAX', 'Paying on the last day', 'The FTA has cautioned that bank transfers may take time. Set your payment date earlier.') +
    band('r', 'BANKING', 'Budgeting on one rate', 'Don\'t build 2027 repayments on a single assumption. Show what 0.25 points either way does to your cash.') +
    '<div class="link">We can review your facility terms with you.</div>',
    'Source: Federal Tax Authority press release, 24 Sep 2025. General practice, not investment advice or a rate forecast. ' + COMPLY)

def rows(rr):
    return ''.join(f'<div class="row"><div class="dt" style="color:{c}">{d}</div><div class="ev">{e}</div></div>' for d, e, c in rr)
NEXTW = [('Tue 8 – Wed 9 Dec', 'US Federal Reserve policy meeting; press conference on 9 Dec (US time)', AMBER)]
LATER = [('Tue 15 Dec', 'Excise returns: final filing deadline', AMBER),
         ('Thu 31 Dec', 'Corporate tax return and payment: nine-month point for periods ended 31 Mar 2026', AMBER),
         ('Fri 1 Jan 2027', 'E-invoicing go-live: in-scope businesses with revenue of AED 50m or more', AMBER)]
SRC5 = 'Scheduled dates only, no forecasts. Sources: federalreserve.gov; FTA announcements; Federal Decree-Law No. 47 of 2022, Arts. 48 and 53 (unless the FTA sets another date); Ministerial Decision No. 244 of 2025, as amended. '

S[5] = page(5, kick(AMBER, '4 · COMING UP: PLAN') + """<h1>Dates to <em style="color:#B7791F">plan around</em></h1>
<div class="kick" style="margin-top:22px;font-size:28px;color:#5b6470">NEXT SEVEN DAYS</div>""" + rows(NEXTW) +
    '<div class="kick" style="margin-top:30px;font-size:28px;color:#5b6470">FURTHER OUT</div>' + rows(LATER), SRC5 + COMPLY)

S[6] = page(6, kick(NAVY, 'ONE PRACTICAL TIP') + """<h1>December close? Start <em style="color:#1F7A4D">three checks</em> now</h1>""" +
    band('g', '', 'Bank', 'Reconcile every account to the latest statement and clear old items.') +
    band('g', '', 'Receivables', 'Agree large balances with customers before the holidays.') +
    band('g', '', 'Stock', 'Fix the count date, the cut-off and who signs.') +
    '<div class="link">We can help you plan the close.</div>',
    'Our suggested practice, for businesses with a 31 December year-end. ' + COMPLY)

S[7] = page(7, f"""<div class="kick">YOUR NEXT STEP</div>
<h1 style="font-size:96px">Which one is yours?</h1>
<div class="body">Message us on WhatsApp and we'll tell you what we'd do first.</div>
<div class="chips">{''.join(f'<div style="background:{TAGC[t]}">{t}</div>' for t in ['TAX','E-INVOICING','BANKING','ACCOUNTING'])}</div>
<div class="wa">WhatsApp 058-2754282</div>
<div class="body" style="text-align:center;color:{BRONZE}">advisory@valorin.ae</div>""",
    'Comes out every Friday. ' + COMPLY + ' Valorin is not an ASP.')

PIN = page(0, f"""<div class="kick">THE CFO WEEK · ISSUE 3</div>
<h1>UAE finance dates: <em>December 2026</em> to 1 January 2027</h1>
{LIGHTS}<div style="margin-top:26px">{rows(NEXTW + LATER)}</div>
<div class="link">Which one is yours? WhatsApp 058-2754282</div>""", SRC5 + 'Valorin is not an ASP. ' + COMPLY, h=1620, n=0)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, html in S.items():
        pg.set_content(html); pg.wait_for_timeout(300)
        over = pg.evaluate("""() => { const m=document.querySelector('.main'), s=document.querySelector('.src');
          const kids=[...m.children].filter(e=>!e.classList.contains('src'));
          const last=Math.max(...kids.map(e=>e.getBoundingClientRect().bottom));
          return s ? last - s.getBoundingClientRect().top : last - m.getBoundingClientRect().bottom }""")
        print('slide', i, 'gap to source line (negative = ok):', round(over))
        pg.screenshot(path=str(HERE / f'slide-{i}.png'))
    pg.set_viewport_size({'width': 1080, 'height': 1620})
    pg.set_content(PIN); pg.wait_for_timeout(300)
    pg.screenshot(path=str(HERE / 'card-pinterest.png'))
    b.close()
