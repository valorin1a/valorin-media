"""CFO Week issue 4 (checklist theme): 7 carousel slides 1080x1350 and a Pinterest cover 1080x1620.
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



def page(i, inner, src='', h=1350, n=7):
    dots = ''.join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, n + 1)) if n else ''
    s = f'<div class="src">{src}</div>' if src else ''
    return (f'<html><head><meta charset="utf-8"><style>{CSS.replace("HPX", str(h) + "px")}</style></head><body>'
            f'<div class="hd"><img src="data:image/png;base64,{LOGO}"><div class="r"><div class="t">The CFO Week</div>'
            f'<div class="s">Issue 4 · 11 Dec 2026</div></div></div>'
            f'<div class="main">{inner}{s}</div>'
            f'<div class="ft"><div class="tl">Finance with Integrity. Growth with Insight.</div>'
            f'<div class="ct">Dubai, UAE · www.valorin.ae · advisory@valorin.ae · 058-2754282</div>'
            f'<div class="dots">{dots}</div></div></body></html>')


CSS += f"""
.box{{display:flex;gap:26px;background:#fff;border:2px solid #e2dccd;border-radius:18px;margin-top:22px;padding:22px 28px}}
.box .cb{{width:70px;height:70px;flex:none;border:5px solid {NAVY};border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:52px;font-weight:800;color:#fff;margin-top:6px}}
.box .cb.on{{background:{NAVY};color:{LGOLD}}} .box .cb.no{{border-color:{RED};color:{RED}}}
.box .x{{font-size:32px;line-height:1.3}} .box .x b{{display:block;font-stretch:75%;font-size:41px;line-height:1.1;margin:8px 0}}
.box .x .tag{{display:inline-block;font-size:22px;padding:3px 16px}}
"""

def box(state, tg, title, text=''):
    mark = {'on': '&#10003;', 'no': '&#10005;', 'off': ''}[state]
    t = f'<span class="tag" style="background:{TAGC[tg]}">{tg}</span>' if tg else ''
    return f'<div class="box"><div class="cb {state}">{mark}</div><div class="x">{t}<b>{title}</b>{text}</div></div>'

def kick(color, text):
    return f'<div class="kick"><span class="pill" style="background:{color}">{text}</span></div>'

def rows(rr):
    return ''.join(f'<div class="row"><div class="dt">{d}</div><div class="ev">{e}</div></div>' for d, e in rr)

S = {}
S[1] = page(1, f"""<div class="kick">TICK IT OFF BEFORE THE HOLIDAYS</div>
<h1 style="font-size:90px">Your 2027 budget may be <em>a quarter point</em> out.</h1>
<div class="body">The Central Bank of the UAE's Base Rate rise took effect on 10 December. Four short lists for your finance team.</div>
""" + box('off', '', 'Last week') + box('off', '', 'Do and avoid next week') + box('off', '', 'Dates coming up') +
    f'<div class="kick" style="margin-top:34px;font-size:40px">Swipe &gt;</div>', COMPLY)

S[2] = page(2, kick(NAVY, '1 · LAST WEEK · 4 – 10 DEC') + '<h1>Two changes <em style="color:inherit">to note</em></h1>' +
    box('on', 'BANKING', 'UAE Base Rate: 3.90% to 4.15%', 'Effective 10 December, after the US Federal Reserve raised its range by 0.25 points on 9 December.') +
    box('on', 'TAX', 'New rule on cash payments', 'A Ministry of Finance decision sets a threshold and controls for refusing input VAT recovery where payment is made, or meant to be made, in cash.') +
    '<div class="link">We can walk through what either means for you.</div>',
    'Sources: Central Bank of the UAE, 9 Dec 2026; US Federal Reserve FOMC statement, 9 Dec 2026; UAE Ministry of Finance news, 9 Dec 2026. ' + COMPLY)

S[3] = page(3, kick(TEAL, '2 · DO NEXT WEEK') + '<h1>Your <em style="color:#1F7A70">to-do</em> list</h1>' +
    box('off', 'BANKING', 'Find your floating-rate debt', 'Note each reference rate and next reset date.') +
    box('off', 'TAX', 'List who you pay in cash', 'Read the new decision before you rely on recovering that VAT.') +
    box('off', 'TAX', 'Excise-registered? File by 15 Dec', 'The final filing date is Tuesday 15 December.') +
    '<div class="link">We can work through the list with you.</div>',
    'Sources: UAE Ministry of Finance news, 9 Dec 2026; Federal Tax Authority announcements. ' + COMPLY)

S[4] = page(4, '<style>.box{margin-top:16px;padding:16px 28px}</style>' + kick(RED, '3 · AVOID NEXT WEEK') + '<h1>Three habits <em>to drop</em></h1>' +
    box('no', 'BANKING', "Forecasting at last month's rate", 'Your facility letter says if and when a change reaches you.') +
    box('no', 'CASH', 'Paying in cash out of habit', "We'd use bank transfer until you've checked how the decision applies to you.") +
    box('no', 'TAX', 'Leaving VAT to 28 December', 'If your return is due then, file and pay earlier.') +
    '<div class="link">We can check your payment calendar with you.</div>',
    'General practice, not investment advice or a rate forecast. VAT date: Federal Tax Authority announcements. ' + COMPLY)

S[5] = page(5, kick(BRONZE, '4 · COMING UP') + """<h1>Dates to <em style="color:#9A6A12">put in the diary</em></h1>
<div class="kick" style="margin-top:22px;font-size:28px;color:#5b6470">NEXT SEVEN DAYS</div>""" +
    rows([('Tue 15 Dec', 'Excise returns: final filing date'),
          ('16 – 17 Dec', 'European Central Bank policy meeting; press conference on 17 Dec')]) +
    '<div class="kick" style="margin-top:28px;font-size:28px;color:#5b6470">FURTHER OUT</div>' +
    rows([('Mon 28 Dec', 'VAT returns: final filing date for those due this month. Check payment too.'),
          ('Thu 31 Dec', 'Corporate tax return and payment: periods ended 31 Mar 2026'),
          ('Fri 1 Jan 2027', 'E-invoicing starts for in-scope businesses with revenue of AED 50m or more')]),
    'Sources: Federal Tax Authority announcements; ecb.europa.eu; Federal Decree-Law No. 47 of 2022, Arts. 48 and 53 (nine months, unless the FTA sets another date; 31 Dec is our calculation); Ministerial Decision No. 244 of 2025, as amended. Valorin is not an ASP. ' + COMPLY)

S[6] = page(6, kick(NAVY, 'ONE NUMBER TO BUDGET') + """<div class="big">AED 25,000</div>
<div class="body" style="font-size:44px">More interest a year on each AED 10 million of floating-rate debt, <b>if</b> your rate rises by the same 0.25 points.</div>""" +
    box('off', '', 'Test it in your 2027 budget', 'Your facility terms decide if and when it applies.') +
    '<div class="link">We can review your facility terms with you.</div>',
    'Illustrative example, not a real company: AED 10,000,000 × 0.25% = AED 25,000 a year, on a constant balance. ' + COMPLY)

S[7] = page(7, f"""<div class="kick">YOUR NEXT STEP</div>
<h1 style="font-size:96px">Which one is yours?</h1>
<div class="body">Message us on WhatsApp and we'll tell you what we'd do first.</div>
<div class="chips">{''.join(f'<div style="background:{TAGC[t]}">{t}</div>' for t in ['BANKING','TAX','CASH','E-INVOICING'])}</div>
<div class="wa">WhatsApp 058-2754282</div>
<div class="body" style="text-align:center;color:{BRONZE}">advisory@valorin.ae</div>""",
    'Comes out every Friday. ' + COMPLY + ' Valorin is not an ASP.')

PIN = page(0, """<style>.box{margin-top:14px;padding:12px 28px}.box .x b{margin:4px 0 2px;font-size:38px}.box .x{font-size:30px}.box .x .tag{font-size:20px;padding:1px 14px}.box .cb{width:60px;height:60px}</style>
<h1 style="margin-top:-12px;font-size:60px">UAE finance checklist: <em>December 2026</em></h1>""" +
    box('off', 'BANKING', 'Base Rate now 4.15%', 'Check floating-rate debt and reset dates.') +
    box('off', 'TAX', 'Cash payments and input VAT', 'New Ministry of Finance decision, 9 December.') +
    box('off', 'TAX', 'Excise returns: 15 December', 'VAT returns due: 28 December.') +
    box('off', 'TAX', 'Periods ended 31 March 2026', 'Corporate tax points to 31 December.') +
    box('off', 'E-INVOICING', 'Revenue AED 50m or more?', 'In-scope businesses go live 1 January 2027.') +
    '<div class="link">Which one is yours? WhatsApp 058-2754282</div>',
    'Sources: Central Bank of the UAE and Ministry of Finance, 9 Dec 2026; Federal Tax Authority; Federal Decree-Law No. 47 of 2022, Arts. 48, 53 (unless the FTA sets another date); Ministerial Decision No. 244 of 2025, as amended. Valorin is not an ASP. ' + COMPLY, h=1620, n=0)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, html in S.items():
        pg.set_content(html); pg.wait_for_timeout(300)
        over = pg.evaluate("""() => { const m=document.querySelector('.main'), s=document.querySelector('.src');
          const kids=[...m.children].filter(e=>!e.classList.contains('src')&&e.tagName!=='STYLE');
          const last=Math.max(...kids.map(e=>e.getBoundingClientRect().bottom));
          return s ? last - s.getBoundingClientRect().top : last - m.getBoundingClientRect().bottom }""")
        print('slide', i, 'gap to source line (negative = ok):', round(over))
        pg.screenshot(path=str(HERE / f'slide-{i}.png'))
    pg.set_viewport_size({'width': 1080, 'height': 1620})
    pg.set_content(PIN); pg.wait_for_timeout(300)
    print('pin gap (negative = ok):', round(pg.evaluate("""() => { const m=document.querySelector('.main'), s=document.querySelector('.src');
      const kids=[...m.children].filter(e=>!e.classList.contains('src')&&e.tagName!=='STYLE');
      return Math.max(...kids.map(e=>e.getBoundingClientRect().bottom)) - s.getBoundingClientRect().top }""")))
    pg.screenshot(path=str(HERE / 'card-pinterest.png'))
    b.close()
