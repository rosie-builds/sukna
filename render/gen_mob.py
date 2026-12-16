# -*- coding: utf-8 -*-
TPL = """<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<link rel="stylesheet" href="base.css">
<style>
body{{background:#DDE3EE}}
.scr{{background:{bg}}}
.mo-appbar{{height:56px;display:flex;align-items:center;justify-content:space-between;padding:0 16px;flex:0 0 auto;background:{bar_bg};border-bottom:1px solid {line};{bar_extra}}}
.mo-title{{font-size:15.5px;font-weight:700;{title_extra}}}
.mo-icb{{width:34px;height:34px;border-radius:11px;background:{soft};display:grid;place-items:center;color:{ink}}}
.mo-search{{height:44px;border-radius:14px;background:#fff;border:1px solid {line};display:flex;align-items:center;gap:9px;padding:0 13px;font-size:12px;color:{muted}}}
.mo-chips{{display:flex;gap:7px;margin-top:11px;overflow:hidden;position:relative}}
.mo-chips:after{{content:"";position:absolute;left:-2px;top:0;bottom:0;width:30px;background:linear-gradient(to right,{bg} 15%,transparent);pointer-events:none}}
.mo-chip{{height:31px;padding:0 9px;border-radius:10px;background:#fff;border:1px solid {line};display:inline-flex;align-items:center;font-size:10.5px;font-weight:600;color:{ink};white-space:nowrap}}
.mo-chip.on{{background:{acc};border-color:{acc};color:{acc_fg}}}
.mo-list{{flex:1;min-height:0;overflow:hidden;display:flex;flex-direction:column;gap:9px;padding-top:12px}}
.mo-card{{background:#fff;border-radius:17px;padding:11px 13px;box-shadow:0 6px 18px rgba(12,20,40,.055);border:1px solid {line}}}
.mo-id{{font-size:11.5px;font-weight:700;color:{acc};letter-spacing:.2px;direction:ltr}}
.mo-pill{{height:21px;padding:0 8px;border-radius:7px;font-size:10px;font-weight:700;display:inline-flex;align-items:center}}
.mo-cust{{font-size:12.5px;font-weight:700}}
.mo-ph{{font-size:10.5px;color:{muted};direction:ltr}}
.mo-svc{{font-size:11.5px;color:{ink};font-weight:600}}
.mo-svc2{{font-size:10.5px;color:{muted}}}
.mo-tot{{font-size:13.5px;font-weight:800;letter-spacing:-.2px}}
.mo-more{{font-size:10.5px;font-weight:700;color:{acc}}}
.mo-sep{{height:1px;background:{line};margin:9px 0 8px}}
.mo-foot{{text-align:center;font-size:10px;color:{muted};padding:2px 0 0}}
{tab_css}
</style></head><body>
<section class="scr on" id="moborders">
  <div class="sb"><span>9:41</span><span class="ic"><span class="bars"><i></i><i></i><i></i><i></i></span><span class="batt"></span></span></div>
  <div class="mo-appbar">
    <div class="row gap10"><div class="mo-icb"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M9 6l6 6-6 6"/></svg></div><div class="mo-title">{page}</div></div>
    <div class="row gap8"><div class="mo-icb"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3a6 6 0 00-6 6c0 4.2 6 12 6 12s6-7.8 6-12a6 6 0 00-6-6z"/><circle cx="12" cy="9" r="2"/></svg></div><div class="mo-icb"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 6h16M4 12h16M4 18h10"/></svg></div></div>
  </div>
  <div class="pad" style="padding-top:12px">
    <div class="mo-search"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6"/></svg><span>{search}</span></div>
    <div class="mo-chips">{chips}</div>
  </div>
  <div class="pad mo-list">{cards}<div class="mo-foot">{foot}</div></div>
  <div class="mo-tabbar">{tabs}</div>
</section>
</body></html>"""

def chips(items, acc_style):
    out=[]
    for i,(t,n) in enumerate(items):
        cls='mo-chip on' if i==0 else 'mo-chip'
        out.append(f'<div class="{cls}">{t} · {n}</div>' if i==0 else f'<div class="{cls}">{t}</div>')
    return ''.join(out)

def card(cid, status, st_bg, st_fg, name, phone, svc, sub, date, total, acc):
    return f"""<div class="mo-card">
      <div class="row between"><div class="mo-id">{cid}</div><span class="mo-pill" style="background:{st_bg};color:{st_fg}">{status}</span></div>
      <div class="row between" style="margin-top:5px"><div class="mo-cust">{name}</div><div class="mo-ph">{phone}</div></div>
      <div class="mo-sep"></div>
      <div class="row between"><div><div class="mo-svc">{svc}</div><div class="mo-svc2">{sub}</div></div><div style="text-align:left"><div class="mo-svc2">{date}</div><div class="mo-tot">{total}</div></div></div>
    </div>"""

def tabs(items, acc):
    return ''.join(items)

IC = {
 'home':'<path d="M3 10.5L12 3l9 7.5"/><path d="M5.5 9.5V21h13V9.5"/>',
 'list':'<path d="M4 7h16M4 12h16M4 17h10"/>',
 'plane':'<path d="M3 13l7-1.5 4-8 2 .5-1.5 8.5 6 2.5v2l-6-1-2 5-2-.5 1-5-5 .5z"/>',
 'yacht':'<path d="M4 17h16l-2 3H6z"/><path d="M12 3v14"/><path d="M12 6l6 8H12"/>',
 'home2':'<path d="M3 21V8l9-5 9 5v13"/><path d="M9 21v-6h6v6"/>',
 'users':'<circle cx="12" cy="8" r="3.6"/><path d="M4.8 20a7.2 7.2 0 0114.4 0"/>',
 'doc':'<path d="M6 3h8l4 4v14H6z"/><path d="M9 12h6M9 16h4"/>',
}
def t(label, icon, on=False):
    cls='t on' if on else 't'
    return (f'<div class="{cls}"><span class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round">{IC[icon]}</svg></span>'
            f'<span class="lbl">{label}</span><span class="bar"></span><span class="dot"></span></div>')

P = {
 'masar': dict(bg='#F5F7FB', bar_bg='#fff', line='#E7EBF3', ink='#0A1024', muted='#6B7691', soft='#F2F5FA',
   acc='#1250F0', acc_fg='#fff', bar_extra='', title_extra="font-family:'IBM Plex Sans Arabic',sans-serif",
   page='الحجوزات', search='ابحث برقم الحجز أو اسم العميل',
   chips=[('الكل','412'),('مكتمل','289'),('قيد التنفيذ','68'),('بانتظار الدفع','41'),('ملغي','14')],
   ok=('#E7F9F1','#00875F'), info=('#EAF0FF','#1250F0'), warn=('#FFF3E0','#B26B00'), bad=('#FFEDED','#C0392B'),
   cards=[('MS-2841','مكتمل','ok','محمد غانم','01012345678','القاهرة → دبي','مصر للطيران MS701 · اقتصادي','12 مارس','23,300 ج.م'),
          ('MS-2840','قيد التنفيذ','info','سارة عبد الله','01123456789','القاهرة → إسطنبول','Turkish TK695 · اقتصادي','14 ديسمبر','7,120 ج.م'),
          ('MS-2839','بانتظار الدفع','warn','أحمد سمير','01234567890','القاهرة → شرم الشيخ','مصر للطيران MS314 · اقتصادي','15 ديسمبر','2,890 ج.م'),
          ('MS-2838','مكتمل','ok','نورهان فؤاد','01555667788','القاهرة → دبي','طيران الإمارات EK924 · أعمال','15 ديسمبر','15,980 ج.م')],
   foot='عرض 1–4 من 412', tabs=[('نظرة عامة','home',False),('الحجوزات','list',True),('الرحلات','plane',False),('العملاء','users',False)]),
 'marsa': dict(bg='#F7F3EA', bar_bg='#fff', line='#E7E2D6', ink='#0B1A20', muted='#7C8A90', soft='#F2EEE3',
   acc='#0C3A4A', acc_fg='#F7F3EA', bar_extra='', title_extra="font-family:'El Messiri','IBM Plex Sans Arabic',sans-serif;font-size:17px",
   page='الحجوزات', search='ابحث برقم الحجز أو اسم العميل',
   chips=[('الكل','78'),('مكتمل','49'),('قيد التنفيذ','16'),('بانتظار العربون','9'),('ملغي','4')],
   ok=('#E8F3ED','#1F6B4F'), info=('#FBF2DC','#8A6A00'), warn=('#FDF1E3','#A9660E'), bad=('#FBEAEA','#A33A32'),
   cards=[('MR-2841','مكتمل','ok','محمد غانم','01012345678','لؤلؤة البحر · الجونة','رحلة يوم · 8 أفراد · طاقم كامل','27 ديسمبر','23,300 ج.م'),
          ('MR-2840','قيد التنفيذ','info','سارة عبد الله','01123456789','يخت الأفق · الغردقة','رحلة يوم · 12 فرد · طاقم كامل','26 ديسمبر','14,200 ج.م'),
          ('MR-2839','بانتظار العربون','warn','أحمد سمير','01234567890','سِدرة · مرسى علم','رحلة يوم · 20 فرد · غداء','24 ديسمبر','32,000 ج.م'),
          ('MR-2838','مكتمل','ok','نورهان فؤاد','01555667788','قارب نورس · سهل حشيش','نصف يوم · 6 أفراد','23 ديسمبر','6,900 ج.م')],
   foot='عرض 1–4 من 78', tabs=[('نظرة عامة','home',False),('الحجوزات','list',True),('اليخوت','yacht',False),('العملاء','users',False)]),
 'sakna': dict(bg='#F7F5F2', bar_bg='#fff', line='#E9E4DC', ink='#12161A', muted='#7B8480', soft='#F0EAE1',
   acc='#1F5E4B', acc_fg='#fff', bar_extra='', title_extra="font-family:'Tajawal','IBM Plex Sans Arabic',sans-serif;font-size:17px;font-weight:800",
   page='الطلبات والمعاينات', search='ابحث برقم الطلب أو اسم العميل',
   chips=[('الكل','126'),('معاينة مؤكدة','64'),('بانتظار التأكيد','31'),('تمت المعاينة','22'),('ملغي','9')],
   ok=('#E8F1EC','#1F5E4B'), info=('#EFE9E0','#7A5230'), warn=('#FBF0E4','#A9660E'), bad=('#FBEAEA','#A33A32'),
   cards=[('SK-2841','معاينة مؤكدة','ok','محمد غانم','01012345678','شقة 3 غرف · Palm Hills','التجمع الخامس · 160 م² · للبيع','16 ديسمبر','4,200,000 ج.م'),
          ('SK-2840','بانتظار التأكيد','warn','سارة عبد الله','01123456789','روف بزنس · جاردينيا','الشيخ زايد · 185 م² · للإيجار','16 ديسمبر','5,600,000 ج.م'),
          ('SK-2839','معاينة مؤكدة','ok','أحمد سمير','01234567890','شقة 2 غرف · ميفيدا','العاصمة الإدارية · 118 م² · للبيع','15 ديسمبر','3,150,000 ج.م'),
          ('SK-2838','تمت المعاينة','info','نورهان فؤاد','01555667788','شقة 3 غرف · سوديك','التجمع الخامس · 150 م² · للبيع','15 ديسمبر','4,850,000 ج.م')],
   foot='عرض 1–4 من 126', tabs=[('نظرة عامة','home',False),('الطلبات','doc',True),('الوحدات','home2',False),('العملاء','users',False)]),
}

TAB = {
 'masar': ('#fff','#95A0B8','#1250F0',64,'1px solid #E7EBF3','2',"""
.mo-tabbar{{height:66px;margin-top:auto;background:#fff;border-top:1px solid #E7EBF3;display:flex;align-items:center;justify-content:space-around;flex:0 0 auto;padding-bottom:9px}}
.mo-tabbar .t{{display:flex;flex-direction:column;align-items:center;gap:2px;font-size:10px;color:#95A0B8;font-weight:600}}
.mo-tabbar .t .ico{{padding:3px 13px;border-radius:11px;display:flex;transition:.2s}}
.mo-tabbar .t.on{{color:#1250F0}}
.mo-tabbar .t.on .ico{{background:#EAF0FF}}
.mo-tabbar svg{{width:20px;height:20px}}
.mo-tabbar .bar,.mo-tabbar .dot{{display:none}}"""),
 'marsa': ('#062330','#8CA3AA','#E8CE7A',76,'none','1.6',"""
.mo-tabbar{{height:76px;margin-top:auto;background:linear-gradient(180deg,#0A2C3A,#062330);border-top:none;border-radius:20px 20px 0 0;box-shadow:0 -8px 22px rgba(6,35,48,.18);display:flex;align-items:center;justify-content:space-around;flex:0 0 auto;padding:6px 6px 10px}}
.mo-tabbar .t{{display:flex;flex-direction:column;align-items:center;gap:3px;font-size:10px;color:#8CA3AA;font-weight:600}}
.mo-tabbar .t .ico{{display:flex}}
.mo-tabbar .t.on{{color:#E8CE7A;font-weight:700}}
.mo-tabbar .t.on .ico{{filter:drop-shadow(0 0 6px rgba(232,206,122,.35))}}
.mo-tabbar svg{{width:22px;height:22px}}
.mo-tabbar .dot{{display:none}}
.mo-tabbar .t.on .dot{{display:block;width:4px;height:4px;border-radius:50%;background:#C9A227;margin-top:1px}}
.mo-tabbar .bar{{display:none}}"""),
 'sakna': ('#F0EAE1','#7B8480','#1F5E4B',70,'1px solid #E3DCCF','1.9',"""
.mo-tabbar{{height:70px;margin-top:auto;background:#F0EAE1;border-top:1px solid #E3DCCF;display:flex;align-items:flex-start;justify-content:space-around;flex:0 0 auto;padding-top:9px}}
.mo-tabbar .t{{display:flex;flex-direction:column;align-items:center;gap:2px;font-size:10px;color:#7B8480;font-weight:600}}
.mo-tabbar .t .ico{{display:flex}}
.mo-tabbar .t.on{{color:#1F5E4B;font-weight:800}}
.mo-tabbar svg{{width:21px;height:21px}}
.mo-tabbar .bar{{display:none}}
.mo-tabbar .t.on .bar{{display:block;width:18px;height:3px;border-radius:2px;background:#1F5E4B;margin-top:2px}}
.mo-tabbar .dot{{display:none}}"""),
}

for name,c in P.items():
    global SW
    SW = TAB[name][5]
    stmap={'ok':c['ok'],'info':c['info'],'warn':c['warn'],'bad':c['bad']}
    cards=''.join(card(cid,st,*stmap[st],nm,ph,svc,sub,dt,tot,c['acc']) for cid,st,stkey,nm,ph,svc,sub,dt,tot in [(a,b,d,e,f,g,h,i,j) for a,b,d,e,f,g,h,i,j in c['cards']] for st in [stkey]) if False else ''.join(
        card(cid, st, stmap[stk][0], stmap[stk][1], nm, ph, svc, sub, dt, tot, c['acc']) for cid,st,stk,nm,ph,svc,sub,dt,tot in c['cards'])
    html=TPL.format(bg=c['bg'],bar_bg=c['bar_bg'],line=c['line'],ink=c['ink'],muted=c['muted'],soft=c['soft'],
        acc=c['acc'],acc_fg=c['acc_fg'],bar_extra=c['bar_extra'],title_extra=c['title_extra'],
        page=c['page'],search=c['search'],chips=chips(c['chips'][:4],None),cards=cards,foot=c['foot'],
        tabs=''.join(t(l,i,o) for l,i,o in c['tabs']), tab_css=TAB[name][6].replace('{{','{').replace('}}','}'))
    open(name+'/mob.html','w').write(html)
    print(name,'ok')
