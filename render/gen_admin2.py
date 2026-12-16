# -*- coding: utf-8 -*-
import re, io

CSS_ADD = """
.pimg{width:100px;height:100px;border-radius:14px;background-size:cover;background-position:center;border:1px solid var(--line);position:relative;flex:0 0 auto}
.pimg.add{border:1.5px dashed #C9D3E6;background:#F8FAFD;display:grid;place-items:center;color:#95A0B8;font-size:10px;text-align:center;line-height:1.5}
.fld{height:40px;border-radius:11px;border:1px solid var(--line);background:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 12px;font-size:11.5px;color:var(--ink)}
.fld.ph{color:#A3ADBE}
.lab2{font-size:10.5px;color:var(--muted);margin-bottom:6px;font-weight:600}
.ta{height:70px;border-radius:11px;border:1px solid var(--line);background:#fff;padding:9px 12px;font-size:11.5px;color:#8A94A8;line-height:1.75}
.seg{display:flex;gap:6px}
.seg .s{height:32px;padding:0 13px;border-radius:9px;border:1px solid var(--line);font-size:11px;font-weight:600;display:flex;align-items:center;color:#3B4460;background:#fff}
.sw{width:38px;height:22px;border-radius:20px;position:relative;flex:0 0 auto}
.sw:after{content:"";position:absolute;top:2.5px;right:2.5px;width:17px;height:17px;border-radius:50%;background:#fff}
.prev{border-radius:15px;overflow:hidden;border:1px solid var(--line)}
.src{font-size:9.5px;font-weight:700;padding:3px 7px;border-radius:6px;display:inline-flex;align-items:center;gap:4px;white-space:nowrap}
.thmb{width:34px;height:34px;border-radius:10px;background-size:cover;background-position:center;flex:0 0 auto}
.act1{height:28px;padding:0 10px;border-radius:8px;font-size:10px;font-weight:700;display:inline-flex;align-items:center}
"""

P = {
 'masar': dict(acc='#1250F0', accg='linear-gradient(140deg,#3B7BFF,#1250F0)', btnfg='#fff', soft='#EAF0FF', softfg='#1250F0',
   nav='الرحلات', noun='الرحلة', title='إضافة رحلة أو باكدج', attr='الدرجة', segs=['اقتصادي','أعمال','أولى'],
   imgs=['airport1','dubai1','wing1'],
   name='دبي · 4 ليالي · نخلة جميرا', desc='رحلة 4 ليالي في دبي مع فندق 5 نجوم ونقل من المطار، الإفطار مشمول.',
   price='12,900 ج.م', old='15,200 ج.م', cat='طيران', stock='24',
   pv_title='دبي · 4 ليالي', pv_sub='فندق 5 نجوم · إفطار · نقل المطار', pv_old='15,200 ج.م', pv_price='12,900 ج.م', pv_badge='وفّر 15%',
   types=['رحلة','باكدج','فندق','عرض','رحلة','قسم','باكدج','فندق'],
   rows=[('دبي · 4 ليالي','dubai1','رحلة','محمد غانم','16 ديسمبر',3),
         ('باكدج الغردقة · 3 ليالي','redsea1','باكدج','سارة عبد الله','15 ديسمبر',7),
         ('فندق نخلة دبي','hotel1','فندق','أحمد سمير','14 ديسمبر',12),
         ('عرض شرم الصيف','dubai2','عرض','نورهان فؤاد','13 ديسمبر',18),
         ('إسطنبول · 5 ليالي','istanbul1','رحلة','خالد منصور','12 ديسمبر',23),
         ('قسم الرحلات الداخلية','airport2','قسم','هبة صلاح','11 ديسمبر',26),
         ('باكدج العمرة · 7 ليالي','takeoff1','باكدج','منى حسن','10 ديسمبر',28),
         ('فندق الغردقة بيتش','hotel2','فندق','عمر فتحي','9 ديسمبر',29)]),
 'marsa': dict(acc='#C9A227', accg='linear-gradient(140deg,#E8CE7A,#C9A227)', btnfg='#241C00', soft='#FBF2DC', softfg='#8A6A00',
   nav='اليخوت', noun='اليخت', title='إضافة يخت أو رحلة', attr='السعة', segs=['4 أفراد','8 أفراد','12 فرد','20 فرد'],
   imgs=['yacht1','redsea1','deck1'],
   name='لؤلؤة البحر · الجونة', desc='يخت 8 أفراد برحلة يوم كامل مع طاقم وغداء على البحر ومعدات سنوركل.',
   price='23,300 ج.م / يوم', old='27,400 ج.م', cat='يخوت', stock='6 حجوزات',
   pv_title='لؤلؤة البحر · الجونة', pv_sub='رحلة يوم · 8 أفراد · طاقم كامل', pv_old='27,400 ج.م', pv_price='23,300 ج.م', pv_badge='وفّر 15%',
   types=['يخت','رحلة','قارب','عرض','يخت','قسم','رحلة','قارب'],
   rows=[('يخت لؤلؤة البحر','yacht1','يخت','محمد غانم','16 ديسمبر',3),
         ('رحلة الجونة اليوم','gouna1','رحلة','سارة عبد الله','15 ديسمبر',7),
         ('قارب نورس','deck1','قارب','أحمد سمير','14 ديسمبر',12),
         ('عرض الغردقة الصيفي','redsea2','عرض','نورهان فؤاد','13 ديسمبر',18),
         ('يخت الأفق','yacht2','يخت','خالد منصور','12 ديسمبر',23),
         ('قسم اليخوت الفاخرة','yacht3','قسم','هبة صلاح','11 ديسمبر',26),
         ('رحلة مرسى علم','snorkel1','رحلة','منى حسن','10 ديسمبر',28),
         ('قارب سِدرة','cabin1','قارب','عمر فتحي','9 ديسمبر',29)]),
 'sakna': dict(acc='#1F5E4B', accg='linear-gradient(140deg,#2C7A62,#1F5E4B)', btnfg='#fff', soft='#E8F1EC', softfg='#1F5E4B',
   nav='الوحدات', noun='الوحدة', title='إضافة وحدة', attr='نوع الوحدة', segs=['شقة','دوبلكس','روف','فيلا'],
   imgs=['apt1','living1','balcony1'],
   name='شقة 3 غرف · بالم هيلز', desc='شقة 160 م² بالتقسيط، 3 غرف وريسبشن كبير ومطبخ مجهز، جاهزة للتسليم.',
   price='4,200,000 ج.م', old='4,600,000 ج.م', cat='بيع', stock='5 وحدات',
   pv_title='شقة 3 غرف · بالم هيلز', pv_sub='التجمع الخامس · 160 م² · للبيع', pv_old='4,600,000 ج.م', pv_price='4,200,000 ج.م', pv_badge='وفّر 9%',
   types=['وحدة','وحدة','وحدة','وحدة','وحدة','مشروع','عرض','وحدة'],
   rows=[('شقة 3 غرف · بالم هيلز','apt1','وحدة','محمد غانم','16 ديسمبر',3),
         ('روف بزنس · جاردينيا','apt2','وحدة','سارة عبد الله','15 ديسمبر',7),
         ('شقة 2 غرف · ميفيدا','apt3','وحدة','أحمد سمير','14 ديسمبر',12),
         ('فيلا الشيخ زايد','villa1','وحدة','نورهان فؤاد','13 ديسمبر',18),
         ('شقة سوديك · التجمع','living1','وحدة','خالد منصور','12 ديسمبر',23),
         ('مشروع جاردينيا','terrace1','مشروع','هبة صلاح','11 ديسمبر',26),
         ('عرض إيجار سكني','balcony1','عرض','منى حسن','10 ديسمبر',28),
         ('تاون هاوس ماونتن فيو','villa2','وحدة','عمر فتحي','9 ديسمبر',29)]),
}

def sidebar_for(side, active_label, add_trash):
    s = side
    s = s.replace('class="mi on"', 'class="mi"')
    if add_trash:
        item = ('<div class="mi on"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">'
                '<path d="M4 7h16M9 7V5h6v2M6 7l1 14h10l1-14"/></svg>سلة المحذوفات</div>')
        i = s.rfind('<div class="mi">')
        s = s[:i] + item + s[i:]
        return s
    # activate nav item by label
    s = re.sub(r'<div class="mi">(?=(?:(?!</div>).)*?%s</div>)' % re.escape(active_label),
               '<div class="mi on">', s, count=1)
    return s

def prod_section(c, side):
    imgs = ''.join('<div class="pimg" style="background-image:url(../../assets/%s.jpg)"></div>' % i for i in c['imgs'])
    segs = ''.join('<div class="s%s">%s</div>' % (' on' if i==0 else '', t) for i,t in enumerate(c['segs']))
    return f"""
<!-- NEW. ADD PRODUCT -->
<section class="scr" id="prod">
  {side}
  <div class="main">
    <div class="top">
      <div><div class="h1" style="font-size:18px">{c['title']}</div><div class="xs mut">مسودة جديدة · لسه منشورة</div></div>
      <div class="row gap10"><div style="height:36px;padding:0 14px;border-radius:11px;background:#F2F5FA;display:flex;align-items:center;font-size:11.5px;color:#5A6480">حفظ كمسودة</div><div style="height:36px;padding:0 16px;border-radius:11px;background:{c['accg']};color:{c['btnfg']};display:flex;align-items:center;font-size:11.5px;font-weight:700">نشر {c['noun']}</div></div>
    </div>
    <div class="body" style="display:flex;gap:14px">
      <div style="flex:1;overflow:hidden;display:flex;flex-direction:column;gap:11px">
        <div class="panel" style="padding:13px 16px">
          <div class="row between"><div class="b" style="font-size:12.5px">الصور</div><div class="xs mut">أول صورة هي الرئيسية · JPG أو PNG حتى 5 ميجا</div></div>
          <div class="row gap10" style="margin-top:11px">{imgs}<div class="pimg add">+<br>إضافة صورة</div><div class="xs mut" style="margin-right:6px;line-height:1.8">اسحب الصور هنا<br>أو اضغط للاختيار</div></div>
        </div>
        <div class="panel" style="padding:13px 16px">
          <div class="b" style="font-size:12.5px;margin-bottom:11px">البيانات الأساسية</div>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:11px">
            <div style="grid-column:1/-1"><div class="lab2">الاسم</div><div class="fld">{c['name']}</div></div>
            <div style="grid-column:1/-1"><div class="lab2">الوصف</div><div class="ta">{c['desc']}</div></div>
            <div><div class="lab2">السعر</div><div class="fld"><span class="b">{c['price']}</span><span class="xs mut">ج.م</span></div></div>
            <div><div class="lab2">السعر قبل الخصم</div><div class="fld ph">{c['old']}</div></div>
            <div><div class="lab2">القسم</div><div class="fld">{c['cat']}<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#95A0B8" stroke-width="2.2"><path d="M6 9l6 6 6-6"/></svg></div></div>
            <div><div class="lab2">المخزون / المتاح</div><div class="fld"><span class="b">{c['stock']}</span><span class="xs mut">متاح للحجز</span></div></div>
            <div style="grid-column:1/-1"><div class="lab2">{c['attr']}</div><div class="seg">{segs}</div></div>
          </div>
        </div>
        <div class="panel" style="padding:13px 16px">
          <div class="row between"><div class="b" style="font-size:12.5px">جدولة خصم أو موسم</div><div class="row gap8"><div class="xs mut">يظهر تلقائي في وقته</div><div class="sw" style="background:{c['acc']}"></div></div></div>
          <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:11px;margin-top:11px">
            <div><div class="lab2">من تاريخ</div><div class="fld"><span>18 ديسمبر 2026</span><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#95A0B8" stroke-width="2"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M8 3v4M16 3v4M3 11h18"/></svg></div></div>
            <div><div class="lab2">إلى تاريخ</div><div class="fld"><span>31 ديسمبر 2026</span><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#95A0B8" stroke-width="2"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M8 3v4M16 3v4M3 11h18"/></svg></div></div>
            <div><div class="lab2">نسبة الخصم</div><div class="fld"><span class="b">15%</span><span class="xs mut">خصم موسم</span></div></div>
          </div>
          <div class="xs mut" style="margin-top:9px">هيتفعّل الخصم تلقائي من 18 ديسمبر ويرجع للسعر الأصلي 31 ديسمبر · تقدر توقف الجدولة في أي وقت.</div>
        </div>
      </div>
      <div style="width:326px;flex:0 0 auto;display:flex;flex-direction:column;gap:11px">
        <div class="panel" style="padding:13px 16px">
          <div class="b" style="font-size:12.5px;margin-bottom:10px">معاينة الكارت</div>
          <div class="prev">
            <div style="height:146px;background:url(../../assets/{c['imgs'][1]}.jpg) center/cover;position:relative"><span class="src" style="position:absolute;top:10px;left:10px;background:#fff;color:{c['acc']};font-size:10px">{c['pv_badge']}</span></div>
            <div style="padding:12px">
              <div class="b" style="font-size:13px">{c['pv_title']}</div>
              <div class="xs mut" style="margin-top:4px">{c['pv_sub']}</div>
              <div class="row between" style="margin-top:10px"><div><div class="xs mut" style="text-decoration:line-through">{c['pv_old']}</div><div class="b" style="font-size:15px;letter-spacing:-.3px">{c['pv_price']}</div></div><div class="pill s" style="background:{c['soft']};color:{c['softfg']}">متاح</div></div>
            </div>
          </div>
        </div>
        <div class="panel" style="padding:13px 16px">
          <div class="b" style="font-size:12.5px;margin-bottom:9px">ملخص</div>
          <div class="row between" style="font-size:11px;margin-bottom:7px"><span class="mut">الحالة</span><span class="pill s" style="background:#FFF3E0;color:#B26B00">مسودة</span></div>
          <div class="row between" style="font-size:11px;margin-bottom:7px"><span class="mut">يظهر في</span><span class="b">18 ديسمبر 2026</span></div>
          <div class="row between" style="font-size:11px;margin-bottom:7px"><span class="mut">الخصم</span><span class="b">15% · 14 يوم</span></div>
          <div class="row between" style="font-size:11px"><span class="mut">الصور</span><span class="b">3 صور</span></div>
        </div>
        <div class="panel" style="padding:13px 16px;background:{c['soft']};box-shadow:none">
          <div class="xs" style="color:{c['softfg']};line-height:1.9">أي أوردر جاي من واتساب على رقم المتجر بيتسجل هنا تلقائي بنفس الشكل، ومش محتاج تدخل يدوي.</div>
        </div>
      </div>
    </div>
  </div>
</section>
"""

def trash_section(c, side):
    rows=''
    for name,img,typ,by,date,left in c['rows']:
        col = '#C0392B' if left<=7 else '#B26B00'
        bg = '#FFF1F0' if left<=7 else '#FFF3E0'
        rows += (f'<tr><td style="padding:10px 12px"><div class="row gap10"><div class="thmb" style="background-image:url(../../assets/{img}.jpg)"></div>'
                 f'<span class="b" style="font-size:11.5px">{name}</span></div></td>'
                 f'<td><span class="pill s" style="background:{c["soft"]};color:{c["softfg"]}">{typ}</span></td>'
                 f'<td class="mut">{by}</td><td class="mut">{date}</td>'
                 f'<td><span class="pill s" style="background:{bg};color:{col}">متبقي {left} يوم</span></td>'
                 f'<td><div class="row gap6"><span class="act1" style="background:#E7F9F1;color:#00875F">استرجاع</span><span class="act1" style="background:#FFF1F0;color:#C0392B">حذف نهائي</span></div></td></tr>')
    return f"""
<!-- NEW. TRASH -->
<section class="scr" id="trash">
  {side}
  <div class="main">
    <div class="top">
      <div><div class="h1" style="font-size:18px">سلة المحذوفات</div><div class="xs mut">أي حذف بيروح هنا · بيتمسح نهائياً بعد 30 يوم · الاسترجاع متاح قبل كده</div></div>
      <div class="row gap10"><div style="height:36px;padding:0 14px;border-radius:11px;background:#F2F5FA;display:flex;align-items:center;font-size:11.5px;color:#5A6480;gap:7px"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>ابحث في المحذوفات</div><div style="height:36px;padding:0 14px;border-radius:11px;background:#FFF1F0;color:#C0392B;display:flex;align-items:center;font-size:11.5px;font-weight:700">تفريغ السلة</div></div>
    </div>
    <div class="body">
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;max-width:700px">
        <div class="kpi"><div class="t">عناصر في السلة</div><div class="n">14</div><div class="d mut">آخر 30 يوم</div></div>
        <div class="kpi"><div class="t">هتتحذف خلال 7 أيام</div><div class="n">3</div><div class="d down">محتاجة قرار</div></div>
        <div class="kpi"><div class="t">استرجعت آخر 30 يوم</div><div class="n">9</div><div class="d up">↑ رجعت للمتجر</div></div>
      </div>
      <div class="row gap8" style="margin:14px 0 11px"><div class="chip act">الكل · 14</div><div class="chip">{c['types'][0]} · 8</div><div class="chip">أقسام · 2</div><div class="chip">عروض · 4</div></div>
      <div class="panel" style="padding:0;overflow:hidden">
        <table>
          <tr><th style="padding:11px 12px">العنصر</th><th>النوع</th><th>حُذف بواسطة</th><th>تاريخ الحذف</th><th>المتبقي</th><th>إجراءات</th></tr>
          {rows}
        </table>
      </div>
      <div class="row between" style="margin-top:10px"><div class="xs mut">عرض 1–8 من 14</div><div class="xs mut">بيتمسح نهائياً بعد 30 يوم من تاريخ الحذف</div></div>
    </div>
  </div>
</section>
"""

def add_source_col(html):
    i = html.find('id="orders"')
    if i < 0: return html
    j = html.find('<table>', i)
    hdr_old = '<th>الحالة</th><th></th>'
    k = html.find(hdr_old, j)
    html = html[:k] + '<th>المصدر</th>' + html[k:] if k>0 else html
    # rows: insert source cell before status pill cell
    out=[]; cnt=0
    for line in html.split('\n'):
        if ('MS-28' in line or 'MR-28' in line or 'SK-28' in line) and '<span class="pill' in line and 'تفاصيل' in line:
            cnt+=1
            src = 'واتساب' if cnt%2 else 'الموقع'
            bg, fg = ('#E7F9F1','#00875F') if src=='واتساب' else ('#EAF0FF','#1250F0')
            cell = f'<td><span class="src" style="background:{bg};color:{fg}">{src}</span></td>'
            line = line.replace('<td><span class="pill', cell + '<td><span class="pill', 1)
        out.append(line)
    return '\n'.join(out)

for name,c in P.items():
    f = name + '/admin.html'
    s = open(f).read()
    if 'id="prod"' in s:
        print(name, 'already'); continue
    side = s[s.find('<aside class="side">'):s.find('</aside>')+8]
    s = s.replace('</style>', CSS_ADD + '</style>')
    s = add_source_col(s)
    new = prod_section(c, sidebar_for(side, c['nav'], False)) + trash_section(c, sidebar_for(side, None, True))
    s = s.replace('</body>', new + '\n</body>')
    open(f,'w').write(s)
    print(name, 'ok', len(s))
