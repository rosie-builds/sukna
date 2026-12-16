#!/usr/bin/env python3
"""Append a 'المواسم والخصومات' section to each project's admin.html + nav item."""
import re, os

ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">'
        '<path d="M20.6 13.4l-7.2 7.2a2 2 0 01-2.8 0l-7-7A2 2 0 013 12.2V5a2 2 0 012-2h7.2a2 2 0 011.4.6l7 7a2 2 0 010 2.8z"/>'
        '<circle cx="7.6" cy="7.6" r="1.5"/></svg>')

CSS = """
.cmp{background:#fff;border-radius:16px;padding:13px 14px;box-shadow:0 8px 20px rgba(11,26,58,.06);display:flex;flex-direction:column;overflow:hidden}
.cmp .per{font-size:10.5px;color:#6B7691;margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.cmp .bar{height:6px;border-radius:6px;background:#EEF1F8;overflow:hidden;margin-top:10px;direction:rtl}
#season .fld{border:1px solid #E2E8F4;box-shadow:0 1px 2px rgba(11,26,58,.03)}
.cmp .bar i{display:block;height:100%;border-radius:6px}
.cmp .bar.dash{background:repeating-linear-gradient(90deg,#E7EBF3 0 5px,transparent 5px 9px)}
.cmp .th{display:flex;gap:6px;margin-top:auto;align-items:center}
.cmp .th .im{width:38px;height:38px;border-radius:10px;background-size:cover;background-position:center;border:1px solid var(--line)}
.cmp .th .more{width:38px;height:38px;border-radius:10px;background:#F2F5FA;display:grid;place-items:center;font-size:9.5px;color:#6B7691;font-weight:700}
.pill.n{background:#F0F2F7;color:#8A94AB}
.excl{display:inline-flex;align-items:center;gap:6px;height:29px;padding:0 9px;border-radius:9px;background:#F5F7FB;font-size:10px;color:#3B4460;white-space:nowrap;max-width:100%;overflow:hidden;text-overflow:ellipsis}
.sw{width:38px;height:22px;border-radius:20px;position:relative;flex:0 0 auto}
.sw i{position:absolute;top:2px;width:18px;height:18px;border-radius:50%;background:#fff}
"""

# ---------------- data ----------------
P = {}

P['masar'] = dict(
    nav_after='الرحلات',
    accent='var(--blue)', accent_hex='#1250F0', chip_on='#EAF0FF',
    camps=[
        dict(t='رحلات الخليج', pct='35%', st='نشط', pill='g', per='10 ديسمبر → 25 ديسمبر 2026',
             bar='solid', fill=44, l='اليوم 7 من 16', r='44% من الفترة',
             th=['dubai1', 'dubai2', 'airport1'], more='+9', act='تعديل', s1='236 حجز', s2='412,300 ج.م'),
        dict(t='عروض رأس السنة', pct='20%', st='نشط', pill='g', per='12 ديسمبر → 31 ديسمبر 2026',
             bar='solid', fill=25, l='اليوم 5 من 20', r='25% من الفترة',
             th=['wing1', 'resort1', 'hotel1'], more='+6', act='تعديل', s1='94 حجز', s2='188,900 ج.م'),
        dict(t='باكدجات إسطنبول', pct='18%', st='قادم', pill='b', per='20 ديسمبر 2026 → 10 يناير 2027',
             bar='dash', fill=0, l='يبدأ خلال 4 أيام', r='20 ديسمبر',
             th=['istanbul1', 'istanbul2', 'hotel2'], more='+4', act='تعديل', s1='متوقع 180 حجز', s2='—'),
        dict(t='عروض الشتاء', pct='25%', st='قادم', pill='b', per='1 يناير → 15 فبراير 2027',
             bar='dash', fill=0, l='يبدأ خلال 16 يوم', r='1 يناير',
             th=['takeoff1', 'redsea1', 'resort1'], more='+12', act='تعديل', s1='متوقع 320 حجز', s2='—'),
        dict(t='الجمعة البيضاء', pct='30%', st='منتهي', pill='n', per='27 نوفمبر → 30 نوفمبر 2026',
             bar='solid', fill=100, l='خلصت 30 نوفمبر', r='100% من الفترة',
             th=['dubai1', 'airport1', 'hotel1'], more='+8', act='تكرار', s1='512 حجز', s2='906,400 ج.م'),
        dict(t='رحلات شرم', pct='12%', st='منتهي', pill='n', per='1 سبتمبر → 30 سبتمبر 2026',
             bar='solid', fill=100, l='خلصت 30 سبتمبر', r='100% من الفترة',
             th=['redsea2', 'snorkel1', 'hotel2'], more='+3', act='تكرار', s1='143 حجز', s2='201,800 ج.م'),
    ],
    excluded=['إسطنبول 5 أيام', 'دبي — بيزنس', 'شرم — نصف يوم'],
    new_name='عروض يناير', new_pct='15%', d1='18 ديسمبر 2026', d2='31 ديسمبر 2026',
    summary=('3', '2', '1'),
)

P['marsa'] = dict(
    nav_after='اليخوت',
    accent='var(--gold)', accent_hex='#C9A227', chip_on='#FBF4DF',
    camps=[
        dict(t='رحلات الغردقة', pct='20%', st='نشط', pill='g', per='10 ديسمبر → 25 ديسمبر 2026',
             bar='solid', fill=44, l='اليوم 7 من 16', r='44% من الفترة',
             th=['yacht1', 'redsea1', 'gouna1'], more='+5', act='تعديل', s1='58 حجز', s2='1,240,600 ج.م'),
        dict(t='رأس السنة على اليخت', pct='25%', st='نشط', pill='g', per='12 ديسمبر → 31 ديسمبر 2026',
             bar='solid', fill=25, l='اليوم 5 من 20', r='25% من الفترة',
             th=['yacht2', 'yacht3', 'deck1'], more='+7', act='تعديل', s1='31 حجز', s2='812,400 ج.م'),
        dict(t='عروض الساحل', pct='15%', st='قادم', pill='b', per='20 ديسمبر 2026 → 10 يناير 2027',
             bar='dash', fill=0, l='يبدأ خلال 4 أيام', r='20 ديسمبر',
             th=['gouna1', 'redsea2', 'snorkel1'], more='+4', act='تعديل', s1='متوقع 40 حجز', s2='—'),
        dict(t='موسم الصيف', pct='18%', st='قادم', pill='b', per='1 يونيو → 31 أغسطس 2027',
             bar='dash', fill=0, l='يبدأ خلال 167 يوم', r='1 يونيو',
             th=['yachtin1', 'yacht1', 'deck1'], more='+9', act='تعديل', s1='متوقع 120 حجز', s2='—'),
        dict(t='الجمعة البيضاء', pct='30%', st='منتهي', pill='n', per='27 نوفمبر → 30 نوفمبر 2026',
             bar='solid', fill=100, l='خلصت 30 نوفمبر', r='100% من الفترة',
             th=['yacht3', 'gouna1', 'redsea1'], more='+6', act='تكرار', s1='96 حجز', s2='2,180,900 ج.م'),
        dict(t='رحلات الغطس', pct='12%', st='منتهي', pill='n', per='1 سبتمبر → 30 سبتمبر 2026',
             bar='solid', fill=100, l='خلصت 30 سبتمبر', r='100% من الفترة',
             th=['snorkel1', 'redsea2', 'yacht2'], more='+3', act='تكرار', s1='44 حجز', s2='388,200 ج.م'),
    ],
    excluded=['يخت لؤلؤة البحر', 'الغطس الكامل', 'يخت الأفق'],
    new_name='عروض يناير', new_pct='15%', d1='18 ديسمبر 2026', d2='31 ديسمبر 2026',
    summary=('3', '2', '1'),
)

P['sakna'] = dict(
    nav_after='الوحدات',
    accent='var(--green2)', accent_hex='#2C7A62', chip_on='#E7F1EC',
    camps=[
        dict(t='خصم الكاش', pct='10%', st='نشط', pill='g', per='10 ديسمبر → 25 ديسمبر 2026',
             bar='solid', fill=44, l='اليوم 7 من 16', r='44% من الفترة',
             th=['apt1', 'living1', 'villa1'], more='+8', act='تعديل', s1='22 طلب', s2='8,420,000 ج.م'),
        dict(t='عروض رأس السنة', pct='20%', st='نشط', pill='g', per='12 ديسمبر → 31 ديسمبر 2026',
             bar='solid', fill=25, l='اليوم 5 من 20', r='25% من الفترة',
             th=['apt2', 'living2', 'balcony1'], more='+11', act='تعديل', s1='14 طلب', s2='5,180,000 ج.م'),
        dict(t='إيجار المصيف', pct='15%', st='قادم', pill='b', per='20 ديسمبر 2026 → 10 يناير 2027',
             bar='dash', fill=0, l='يبدأ خلال 4 أيام', r='20 ديسمبر',
             th=['apt3', 'terrace1', 'kitchen1'], more='+5', act='تعديل', s1='متوقع 30 طلب', s2='—'),
        dict(t='موسم الصيف', pct='18%', st='قادم', pill='b', per='1 يونيو → 31 أغسطس 2027',
             bar='dash', fill=0, l='يبدأ خلال 167 يوم', r='1 يونيو',
             th=['villa2', 'terrace1', 'bed1'], more='+7', act='تعديل', s1='متوقع 48 طلب', s2='—'),
        dict(t='الجمعة البيضاء', pct='25%', st='منتهي', pill='n', per='27 نوفمبر → 30 نوفمبر 2026',
             bar='solid', fill=100, l='خلصت 30 نوفمبر', r='100% من الفترة',
             th=['apt1', 'kitchen2', 'bed2'], more='+9', act='تكرار', s1='31 طلب', s2='12,640,000 ج.م'),
        dict(t='عروض سبتمبر', pct='12%', st='منتهي', pill='n', per='1 سبتمبر → 30 سبتمبر 2026',
             bar='solid', fill=100, l='خلصت 30 سبتمبر', r='100% من الفترة',
             th=['apt2', 'living1', 'balcony1'], more='+4', act='تكرار', s1='18 طلب', s2='6,120,000 ج.م'),
    ],
    excluded=['بالم هيلز 3 غرف', 'فيلا الساحل', 'روف التجمع'],
    new_name='عروض يناير', new_pct='15%', d1='18 ديسمبر 2026', d2='31 ديسمبر 2026',
    summary=('3', '2', '1'),
)

TITLES = {'masar': 'المواسم والخصومات', 'marsa': 'المواسم والخصومات', 'sakna': 'المواسم والخصومات'}
SUBS = {'masar': '6 حملات · الخصم بيتفعل وبيقف لوحده في الميعاد',
        'marsa': '6 حملات · الخصم بيتفعل وبيقف لوحده في الميعاد',
        'sakna': '6 حملات · الخصم بيتفعل وبيقف لوحده في الميعاد'}

FIELDS = {'masar': ['اسم الحملة', 'نسبة الخصم', 'من تاريخ', 'إلى تاريخ'],
          'marsa': ['اسم الحملة', 'نسبة الخصم', 'من تاريخ', 'إلى تاريخ'],
          'sakna': ['اسم الحملة', 'نسبة الخصم', 'من تاريخ', 'إلى تاريخ']}


def find_close(s, start):
    """index just after the matching </div> for the <div ...> beginning at start"""
    depth = 0
    i = start
    while True:
        nxt_open = s.find('<div', i)
        nxt_close = s.find('</div>', i)
        if nxt_close == -1:
            return -1
        if nxt_open != -1 and nxt_open < nxt_close:
            depth += 1
            i = nxt_open + 4
        else:
            depth -= 1
            i = nxt_close + 6
            if depth == 0:
                return i


def card(c, p):
    acc = p['accent']
    barcls = 'bar' + (' dash' if c['bar'] == 'dash' else '')
    fill = ('<i style="width:%d%%;background:%s"></i>' % (c['fill'], acc)) if c['fill'] else ''
    ths = ''.join('<div class="im" style="background-image:url(../../assets/%s.jpg)"></div>' % t for t in c['th'])
    pctcol = acc if c['st'] != 'منتهي' else '#9AA3B7'
    actcol = acc if c['act'] == 'تعديل' else '#9AA3B7'
    return f"""      <div class="cmp">
        <div class="row between" style="align-items:flex-start">
          <div>
            <div class="b" style="font-size:13px">{c['t']}</div>
            <div class="per">{c['per']}</div>
          </div>
          <div style="text-align:left">
            <div style="font-size:19px;font-weight:700;letter-spacing:-.5px;color:{pctcol};direction:ltr">{c['pct']}</div>
            <div class="pill {c['pill']}" style="margin-top:5px;height:20px;font-size:9.5px">{c['st']}</div>
          </div>
        </div>
        <div class="{barcls}">{fill}</div>
        <div class="row between xs mut" style="margin-top:6px"><span>{c['l']}</span><span>{c['r']}</span></div>
        <div class="row between" style="margin-top:11px;padding-top:9px;border-top:1px dashed #EDF0F7">
          <div><div class="xs mut">مبيعات الحملة</div><div class="b" style="font-size:12px;margin-top:3px">{c['s1']}</div></div>
          <div style="text-align:left"><div class="xs mut">إيراد الحملة</div><div class="b" style="font-size:12px;margin-top:3px">{c['s2']}</div></div>
        </div>
        <div class="th">{ths}<div class="more">{c['more']}</div>
          <div class="row gap10" style="margin-inline-start:auto">
            <span class="xs b" style="color:{actcol}">{c['act']}</span>
            <span class="xs mut">إيقاف</span>
          </div>
        </div>
      </div>"""


def build(n):
    p = P[n]
    acc = p['accent']
    cards = '\n'.join(card(c, p) for c in p['camps'])
    excl = ''.join('<div class="excl">%s</div>' % e for e in p['excluded'])
    body = f"""    <div class="body" style="padding:16px 26px 16px;display:flex;flex-direction:column;height:830px">
      <div class="row between" style="margin-bottom:12px;flex:0 0 auto">
        <div class="row gap8">
          <span class="pill" style="background:{p['chip_on']};color:{acc};height:30px;padding:0 12px;border-radius:10px;font-size:11.5px">الحملات</span>
          <span class="chip" style="height:30px;font-size:11px">الكل 6</span>
          <span class="chip" style="height:30px;font-size:11px">نشطة 3</span>
          <span class="chip" style="height:30px;font-size:11px">قادمة 2</span>
          <span class="chip" style="height:30px;font-size:11px">منتهية 1</span>
        </div>
        <div class="xs mut">النهاردة الأربعاء 16 ديسمبر 2026 · الخصم بيتطبق على السعر المعروض</div>
      </div>

      <div style="display:flex;gap:14px;flex:1;overflow:hidden">
        <div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,minmax(0,1fr));gap:12px;height:100%;min-height:0">
{cards}
        </div>

        <div class="panel" style="width:346px;flex:0 0 auto;padding:16px;height:fit-content">
          <div class="row between"><div class="b" style="font-size:13.5px">جدولة خصم جديد</div>
            <div class="pill n" style="height:20px;font-size:9.5px">مسودة</div></div>
          <div class="xs mut" style="margin-top:3px;line-height:1.7">الحملة بتظهر لوحدها في المتجر أول ما ميعادها يبدأ</div>

          <div style="margin-top:13px">
            <div class="xs mut" style="margin-bottom:5px">اسم الحملة</div>
            <div class="fld" style="justify-content:flex-start"><span class="b">{p['new_name']}</span></div>
          </div>
          <div style="margin-top:10px">
            <div class="xs mut" style="margin-bottom:5px">نسبة الخصم</div>
            <div class="fld" style="justify-content:flex-start;gap:6px"><span class="b" style="font-size:13px">{p['new_pct']}</span><span class="xs mut">على السعر</span></div>
          </div>
          <div style="display:flex;gap:8px;margin-top:10px">
            <div style="flex:1"><div class="xs mut" style="margin-bottom:5px">من تاريخ</div>
              <div class="fld" style="padding:0 10px;font-size:10.5px">{p['d1']}</div></div>
            <div style="flex:1"><div class="xs mut" style="margin-bottom:5px">إلى تاريخ</div>
              <div class="fld" style="padding:0 10px;font-size:10.5px">{p['d2']}</div></div>
          </div>

          <div class="row between" style="margin-top:13px;background:#F7F9FD;border-radius:12px;padding:10px 11px">
            <div><div class="b" style="font-size:11.5px">يظهر تلقائي في المواعيد</div>
              <div class="xs mut" style="margin-top:2px">يتفعل 12:00 ص · يقف 11:59 م</div></div>
            <div class="sw" style="background:{acc}"><i style="inset-inline-start:2px"></i></div>
          </div>

          <div class="xs mut" style="margin:13px 0 6px">منتجات مستثناة من الخصم</div>
          <div style="display:flex;flex-wrap:wrap;gap:6px">{excl}
            <div class="excl" style="background:{p['chip_on']};color:{acc}">+ إضافة</div>
          </div>

          <div class="xs" style="margin-top:12px;color:#6B7691;line-height:1.8;background:#F7F9FD;border-radius:12px;padding:10px 11px">
            السعر القديم بيتشطب جنب الجديد، والحملة بتتشال لوحدها بعد تاريخ النهاية.
          </div>

          <div class="row gap8" style="margin-top:13px">
            <div class="btn" style="flex:1;height:42px;font-size:12.5px;border-radius:12px;background:{acc};box-shadow:none">جدولة الخصم</div>
            <div class="btn ghost" style="height:42px;padding:0 16px;font-size:12px;border-radius:12px">إلغاء</div>
          </div>
          <div class="row between xs mut" style="margin-top:11px"><span>3 نشطة · 2 قادمة · 1 منتهية</span><span>آخر تعديل 12:04 م</span></div>
        </div>
      </div>
    </div>"""
    return body


def main():
    for n in ['masar', 'marsa', 'sakna']:
        f = n + '/admin.html'
        s = open(f).read()
        p = P[n]

        # 1. CSS once
        if '.cmp{' not in s:
            s = s.replace('</style>', CSS + '</style>', 1)

        # 2. nav item in every sidebar (idempotent)
        if 'data-season' not in s:
            anchor = p['nav_after']
            out, idx = [], 0
            while True:
                k = s.find('>' + anchor + '</div>', idx)
                if k == -1:
                    out.append(s[idx:])
                    break
                end = k + len('>' + anchor + '</div>')
                out.append(s[idx:end])
                out.append('\n    <div class="mi" data-season>' + ICON + 'المواسم والخصومات</div>')
                idx = end
            s = ''.join(out)

        # 3. season section
        if 'id="season"' not in s:
            i = s.find('<section class="scr" id="orders">')
            j = s.find('</section>', i) + len('</section>')
            sec = s[i:j]
            aside = sec[sec.find('<aside'):sec.find('</aside>') + 8]
            ts = sec.find('<div class="top">')
            te = find_close(sec, ts)
            top = sec[ts:te]
            # active nav = season item
            aside = aside.replace('class="mi on"', 'class="mi"')
            aside = aside.replace('<div class="mi" data-season>', '<div class="mi on" data-season>')
            # title + subtitle
            top = re.sub(r'(<div class="h1"[^>]*>).*?(</div><div class="xs mut">).*?(</div></div>)',
                         r'\g<1>' + TITLES[n] + r'\g<2>' + SUBS[n] + r'\g<3>', top, count=1, flags=re.S)
            newsec = ('<!-- SEASONS -->\n<section class="scr" id="season">\n' + aside +
                      '\n  <div class="main">\n    ' + top + '\n' + build(n) + '\n  </div>\n</section>\n\n')
            k = s.find('<script>')
            s = s[:k] + newsec + s[k:]
        open(f, 'w').write(s)
        print(n, 'ok', len(s))


if __name__ == '__main__':
    main()
