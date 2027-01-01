"""CFO Week issue 5 (big number theme): 7 carousel slides 1080x1350 and a Pinterest cover 1080x1620.
Run: python3 build_slides.py  (needs playwright + the preinstalled Chromium)."""
import base64, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
LOGO = base64.b64encode((HERE / '../studio/daily/valorin_logo.png').read_bytes()).decode()
NAVY, DEEP, GOLD, LGOLD, IVORY, RED, TEAL, BRONZE = '#13283E', '#0E1F32', '#B29A75', '#D8C49D', '#F5F2EA', '#C0392B', '#1F7A70', '#9A6A12'
TAGC = {'TAX': NAVY, 'CASH': TEAL, 'E-INVOICING': BRONZE, 'BANKING': '#46628A', 'ACCOUNTING': '#5B4B7A'}
COMPLY = ('General information only, not legal or tax advice. Valorin is an independent advisory firm, '
          'not affiliated with the FTA or MoF.')
ISSUE = 'Issue 5 · 1 Jan 2027'

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:HPX;background:#fff;font-family:Roboto;color:{NAVY};position:relative;overflow:hidden}}
.hd{{height:150px;display:flex;align-items:center;justify-content:space-between;padding:0 44px;border-bottom:5px solid {GOLD}}}
.hd img{{height:68px}}
.hd .r{{text-align:right}} .hd .t{{font-stretch:75%;font-weight:700;font-size:38px}} .hd .s{{font-size:23px;color:{GOLD};margin-top:6px}}
.main{{position:absolute;top:155px;left:0;right:0;bottom:150px;background:{IVORY};padding:36px 64px 0}}
.kick{{font-stretch:75%;font-weight:700;font-size:32px;color:{BRONZE};letter-spacing:1px}}
.pill{{display:inline-block;color:#fff;border-radius:12px;padding:8px 24px;font-stretch:75%;font-weight:700;font-size:34px}}
h1{{font-stretch:75%;font-weight:700;font-size:70px;line-height:1.04;margin:16px 0 0}}
h1 em{{font-style:normal;color:{RED}}}
.body{{font-size:34px;line-height:1.32;margin-top:22px}}
.link{{font-size:32px;color:{TEAL};font-weight:500;margin-top:16px}}
.src{{position:absolute;left:64px;right:64px;bottom:22px;font-size:22px;line-height:1.3;color:#5b6470}}
.ft{{position:absolute;left:0;right:0;bottom:0;height:150px;background:{DEEP};text-align:center;color:#fff}}
.ft .tl{{color:{LGOLD};font-size:29px;padding-top:16px}} .ft .ct{{font-size:24px;margin-top:12px}}
.dots{{display:flex;gap:18px;justify-content:center;margin-top:14px}} .dots i{{width:14px;height:14px;border-radius:50%;background:#46566a}} .dots i.on{{background:{GOLD}}}
.bn{{display:flex;background:#fff;border-radius:18px;margin-top:14px;overflow:hidden;border:2px solid #e2dccd}}
.bn .n{{width:290px;flex:none;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;text-align:center;padding:10px}}
.bn .n b{{font-stretch:75%;font-weight:800;font-size:76px;line-height:1}}
.bn .n span{{font-size:22px;letter-spacing:1px;margin-top:8px;font-weight:600}}
.bn .x{{padding:12px 24px 14px 26px;font-size:31px;line-height:1.28}}
.bn .x b{{display:block;font-stretch:75%;font-size:40px;line-height:1.1;margin:6px 0 6px}}
.bn .x .tag{{display:inline-block;font-stretch:75%;font-weight:700;font-size:22px;color:#fff;border-radius:30px;padding:3px 16px}}
.row{{display:flex;gap:24px;align-items:flex-start;padding:16px 0;border-bottom:2px solid #e2dccd}}
.row .dt{{font-stretch:75%;font-weight:700;font-size:34px;width:300px;flex:none}}
.row .ev{{font-size:31px;line-height:1.25}}
.big{{font-stretch:75%;font-weight:800;font-size:190px;line-height:1;color:{RED};margin-top:14px}}
.wa{{background:{GOLD};border-radius:60px;text-align:center;font-stretch:75%;font-weight:700;font-size:60px;padding:22px 0;margin-top:30px;color:{NAVY}}}
.chips{{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:28px}}
.chips div{{text-align:center;font-stretch:75%;font-weight:700;font-size:40px;color:#fff;border-radius:44px;padding:16px 0}}
"""

def page(i, inner, src='', h=1350, n=7):
    dots = ''.join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, n + 1)) if n else ''
    s = f'<div class="src">{src}</div>' if src else ''
    return (f'<html><head><meta charset="utf-8"><style>{CSS.replace("HPX", str(h) + "px")}</style></head><body>'
            f'<div class="hd"><img src="data:image/png;base64,{LOGO}"><div class="r"><div class="t">The CFO Week</div>'
            f'<div class="s">{ISSUE}</div></div></div>'
            f'<div class="main">{inner}{s}</div>'
            f'<div class="ft"><div class="tl">Finance with Integrity. Growth with Insight.</div>'
            f'<div class="ct">Dubai, UAE · www.valorin.ae · advisory@valorin.ae · 058-2754282</div>'
            f'<div class="dots">{dots}</div></div></body></html>')

def blk(color, num, lab, tg, title, text=''):
    return (f'<div class="bn"><div class="n" style="background:{color}"><b>{num}</b><span>{lab}</span></div>'
            f'<div class="x"><span class="tag" style="background:{TAGC[tg]}">{tg}</span><b>{title}</b>{text}</div></div>')

def kick(color, text):
    return f'<div class="kick"><span class="pill" style="background:{color}">{text}</span></div>'

def rows(rr):
    return ''.join(f'<div class="row"><div class="dt">{d}</div><div class="ev">{e}</div></div>' for d, e in rr)

S = {}
S[1] = page(1, f"""<div class="kick">THE CFO WEEK · FRI 1 JAN 2027</div>
<div class="big" style="font-size:230px">1 JAN</div>
<h1 style="font-size:84px">Two UAE finance rules start <em>today</em>.</h1>
<div class="body">E-invoicing for in-scope businesses with revenue of AED 50m or more, and a cash-payment rule for input VAT. Four short lists.</div>
<div class="kick" style="margin-top:28px;font-size:40px">Swipe &gt;</div>""",
    'Sources: Ministerial Resolution No. 66 of 2026 (UAE Ministry of Finance); Ministerial Decision No. 256 of 2026 (UAE Ministry of Finance). Valorin is not an ASP. ' + COMPLY)

S[2] = page(2, kick(NAVY, '1 · LAST WEEK · 25 – 31 DEC') + '<h1>Two dates <em>passed</em></h1>' +
    blk('#46628A', '30 DEC', 'FED MINUTES', 'BANKING', 'US Fed minutes out', 'The Federal Reserve published the minutes of its 8–9 December meeting. The target range is 4 to 4¼ per cent.') +
    blk(NAVY, '31 DEC', 'NINE MONTHS', 'TAX', 'Corporate tax point', 'Periods ended 31 March 2026 reach nine months on 31 December, unless the FTA sets another date.') +
    '<div class="link">We can walk through what either means for you.</div>',
    'Sources: federalreserve.gov (FOMC calendar and minutes, Dec 2026); Federal Decree-Law No. 47 of 2022, Arts. 48 and 53 (31 Dec is our calculation). ' + COMPLY)

S[3] = page(3, kick(TEAL, '2 · DO NEXT WEEK · 2 – 8 JAN') + '<h1>Your <em style="color:#1F7A70">to-do</em> list</h1>' +
    blk(BRONZE, '1 JAN', 'GO-LIVE', 'E-INVOICING', 'Watch the first invoices', 'Check what was sent each day. Name who fixes a rejection.') +
    blk(TEAL, 'CASH', 'SUPPLIERS', 'TAX', 'List cash suppliers', 'Read the Ministry of Finance decision before you rely on input VAT recovery.') +
    blk('#5B4B7A', '31 DEC', 'CLOSING BALANCE', 'ACCOUNTING', 'Match opening balances', 'Compare each account with its closing balance on 31 December.') +
    '<div class="link">We can work through the list with you.</div>',
    'Sources: Ministerial Resolution No. 66 of 2026 and Ministerial Decision No. 256 of 2026 (UAE Ministry of Finance). Valorin is not an ASP. ' + COMPLY)

S[4] = page(4, kick(RED, '3 · AVOID NEXT WEEK') + '<h1>Three habits <em>to drop</em></h1>' +
    blk(RED, 'AED 50m', 'REVENUE TEST', 'E-INVOICING', 'Assuming 1 January is yours', 'Below AED 50m, in-scope businesses have a later date: appoint a provider by 31 March, start 1 July 2027.') +
    blk(RED, 'CASH', 'BY HABIT', 'CASH', 'Paying in cash by habit', 'Check the thresholds first.') +
    blk(RED, 'NOTE', 'IN WRITING', 'ACCOUNTING', 'Silent year-end fixes', 'Explain each late entry in writing before you lock last year.') +
    '<div class="link">We can check your list with you.</div>',
    'General practice advice. Dates: Ministerial Decision No. 244 of 2025, as amended (UAE Ministry of Finance). Valorin is not an ASP. ' + COMPLY)

S[5] = page(5, kick(BRONZE, '4 · COMING UP') + """<h1>Dates to <em style="color:#9A6A12">put in the diary</em></h1>""" +
    rows([('Today, Fri 1 Jan', 'New Year public holiday. E-invoicing starts for in-scope businesses with revenue of AED 50m or more.'),
          ('2 – 8 Jan', 'No other dates in this issue.')]) +
    '<div class="kick" style="margin-top:26px;font-size:28px;color:#5b6470">FURTHER OUT</div>' +
    rows([('26 – 27 Jan', 'US Federal Reserve meeting'),
          ('Wed 31 Mar', 'E-invoicing: provider appointment date, revenue below AED 50m'),
          ('Thu 1 Jul', 'E-invoicing starts, revenue below AED 50m')]),
    'Sources: u.ae public holidays (New Year, 1 January); UAE Ministry of Finance, Ministerial Decision No. 244 of 2025 as amended; federalreserve.gov FOMC calendar. Valorin is not an ASP. ' + COMPLY)

S[6] = page(6, kick(NAVY, 'ONE NUMBER TO CHECK') + """<div class="big">AED 100,000</div>
<div class="body" style="font-size:42px">Cash-payment threshold per supply in Ministerial Decision No. 256 of 2026.</div>
<div class="body">The second threshold is AED 1,000,000 over 12 consecutive months. It applies to supplies made on or after 1 January 2027.</div>""" +
    '<div class="link">We can check your cash payments against both limits.</div>',
    'Source: UAE Ministry of Finance, news of 9 Dec 2026 and Ministerial Decision No. 256 of 2026. Read the decision for how the thresholds apply to you. ' + COMPLY)

S[7] = page(7, f"""<div class="kick">YOUR NEXT STEP</div>
<h1 style="font-size:96px">Which one is yours?</h1>
<div class="body">Message us on WhatsApp and we'll tell you what we'd do first.</div>
<div class="chips">{''.join(f'<div style="background:{TAGC[t]}">{t}</div>' for t in ['E-INVOICING','TAX','BANKING','ACCOUNTING'])}</div>
<div class="wa">WhatsApp 058-2754282</div>
<div class="body" style="text-align:center;color:{BRONZE}">advisory@valorin.ae</div>""",
    'Comes out every Friday. ' + COMPLY + ' Valorin is not an ASP.')

PIN = page(0, """<style>.bn{margin-top:14px}.bn .n b{font-size:60px}.bn .x{font-size:28px;padding:12px 20px}.bn .x b{font-size:36px}.bn .n{width:250px}</style>
<h1 style="margin-top:-8px;font-size:60px">UAE finance checklist: <em>January 2027</em></h1>""" +
    blk(BRONZE, '1 JAN', 'GO-LIVE', 'E-INVOICING', 'Revenue AED 50m or more?', 'In-scope businesses start e-invoicing.') +
    blk(TEAL, '100,000', 'AED PER SUPPLY', 'TAX', 'Cash payments and input VAT', 'New Ministry of Finance thresholds.') +
    blk('#5B4B7A', '31 DEC', 'CLOSING BALANCE', 'ACCOUNTING', 'Opening balances match?', 'Compare each account with 31 December.') +
    blk('#46628A', '26 – 27 JAN', 'US FED', 'BANKING', 'Next US Fed meeting', 'Check floating-rate reset dates.') +
    '<div class="link">Which one is yours? WhatsApp 058-2754282</div>',
    'Sources: UAE Ministry of Finance (Ministerial Resolution No. 66 of 2026; Ministerial Decision No. 256 of 2026); federalreserve.gov. Valorin is not an ASP. ' + COMPLY, h=1620, n=0)

def gap(pg):
    return pg.evaluate("""() => { const m=document.querySelector('.main'), s=document.querySelector('.src');
      const kids=[...m.children].filter(e=>!e.classList.contains('src')&&e.tagName!=='STYLE');
      const last=Math.max(...kids.map(e=>e.getBoundingClientRect().bottom));
      return s ? last - s.getBoundingClientRect().top : last - m.getBoundingClientRect().bottom }""")

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, html in S.items():
        pg.set_content(html); pg.wait_for_timeout(300)
        print('slide', i, 'gap to source line (negative = ok):', round(gap(pg)))
        pg.screenshot(path=str(HERE / f'slide-{i}.png'))
    pg.set_viewport_size({'width': 1080, 'height': 1620})
    pg.set_content(PIN); pg.wait_for_timeout(300)
    print('pin gap (negative = ok):', round(gap(pg)))
    pg.screenshot(path=str(HERE / 'card-pinterest.png'))
    b.close()
