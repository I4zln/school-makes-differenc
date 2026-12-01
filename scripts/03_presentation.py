import json
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
K=json.load(open('out/kpis.json')); G,M=K['GP'],K['MS']
NAVY,TEAL,CORAL,SAND,GREY,WHITE=[RGBColor.from_string(x) for x in ['1F2A44','2A9D8F','E76F51','F7F5F0','6B7280','FFFFFF']]
F='Tajawal'
p=Presentation(); p.slide_width=Inches(13.333); p.slide_height=Inches(7.5); W,H=p.slide_width,p.slide_height
blank=p.slide_layouts[6]; num=[0]
def rect(s,x,y,w,h,col,shape=MSO_SHAPE.RECTANGLE):
    r=s.shapes.add_shape(shape,x,y,w,h); r.fill.solid(); r.fill.fore_color.rgb=col; r.line.fill.background(); return r
def txt(s,x,y,w,h,lines,size=20,col=NAVY,bold=False,align=PP_ALIGN.RIGHT,anchor=MSO_ANCHOR.TOP,space=6):
    tb=s.shapes.add_textbox(x,y,w,h); tf=tb.text_frame; tf.word_wrap=True; tf.vertical_anchor=anchor
    for m in ('margin_left','margin_right','margin_top','margin_bottom'): setattr(tf,m,0)
    if isinstance(lines,str): lines=[lines]
    for i,l in enumerate(lines):
        if isinstance(l,str): l=dict(t=l)
        para=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        para.alignment=l.get('align',align); para.space_after=Pt(l.get('space',space))
        para._p.get_or_add_pPr().set('rtl','1')
        r=para.add_run(); r.text=l['t']; f=r.font; f.name=F; f.size=Pt(l.get('size',size)); f.bold=l.get('bold',bold); f.color.rgb=l.get('col',col)
        rPr=r._r.get_or_add_rPr(); cs=rPr.makeelement(qn('a:cs'),{'typeface':F}); rPr.append(cs)
    return tb
def slide(kicker,title):
    s=p.slides.add_slide(blank); num[0]+=1
    rect(s,0,0,W,H,WHITE); rect(s,W-Inches(.18),0,Inches(.18),H,TEAL)
    txt(s,Inches(.7),Inches(.45),Inches(11.9),Inches(.4),kicker,14,TEAL,True)
    txt(s,Inches(.7),Inches(.8),Inches(11.9),Inches(.9),title,30,NAVY,True)
    txt(s,Inches(.5),H-Inches(.55),Inches(6),Inches(.3),f'هل المدرسة تصنع الفرق؟  ·  {num[0]}',11,GREY,align=PP_ALIGN.LEFT)
    return s
def card(s,x,y,w,h,big,label,col=NAVY,bg=SAND):
    rect(s,x,y,w,h,bg,MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0]=.08
    txt(s,x+Inches(.25),y+Inches(.2),w-Inches(.5),Inches(.8),big,34,col,True)
    txt(s,x+Inches(.25),y+Inches(1.0),w-Inches(.5),h-Inches(1.1),label,14,GREY)
def pic(s,f,x,y,w): s.shapes.add_picture('out/charts/'+f,x,y,width=w)
pct=lambda v:f'{v*100:.1f}%'

# 1 cover
s=p.slides.add_slide(blank); num[0]+=1; rect(s,0,0,W,H,NAVY); rect(s,0,H-Inches(.25),W,Inches(.25),TEAL)
txt(s,Inches(.9),Inches(1.3),Inches(11.5),Inches(.5),'المشروع النهائي · معسكر البيانات Ctrl + A',16,RGBColor.from_string('8FD3CA'),True)
txt(s,Inches(.9),Inches(2.0),Inches(11.5),Inches(1.4),'هل المدرسة تصنع الفرق؟',58,WHITE,True)
txt(s,Inches(.9),Inches(3.3),Inches(11.5),Inches(.8),'تحليل العوامل المرتبطة بالأداء الأكاديمي لـ 649 طالباً في مدرستين ثانويتين',22,RGBColor.from_string('D6DAE3'))
txt(s,Inches(.9),Inches(5.0),Inches(11.5),Inches(1.2),[dict(t='الفريق',size=13,col=RGBColor.from_string('8FD3CA'),bold=True),dict(t='عبدالعزيز المطرفي (الليدر)  ·  أنس شقدار  ·  عبدالملك خياط',size=20,col=WHITE)])
# 2 question
s=slide('01 · السؤال والجهة المستفيدة','من أين يأتي فرق الأداء بين مدرستين؟')
rect(s,Inches(.7),Inches(2.0),Inches(11.9),Inches(1.5),SAND,MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0]=.08
txt(s,Inches(1.0),Inches(2.25),Inches(11.3),Inches(1.1),[dict(t='السؤال التحليلي',size=14,col=TEAL,bold=True),dict(t='هل يرجع فرق الأداء بين المدرستين إلى المدرسة نفسها، أم إلى خصائص الطلاب الملتحقين بها؟',size=22,bold=True)])
txt(s,Inches(6.9),Inches(3.9),Inches(5.7),Inches(2.5),[dict(t='الجهة المستفيدة',size=14,col=TEAL,bold=True),dict(t='إدارة التعليم وقيادة مدرسة MS',size=20,bold=True),dict(t='تحتاج أن تعرف: هل تكفي معالجة "نوعية الطلاب" أم أن هناك فجوة داخل المدرسة نفسها تحتاج تدخلاً؟',size=16,col=GREY)])
txt(s,Inches(.7),Inches(3.9),Inches(5.7),Inches(2.5),[dict(t='القرار الذي ندعمه',size=14,col=CORAL,bold=True),dict(t='أين توجّه المدرسة جهود الدعم الأكاديمي، ومتى تبدأ؟',size=20,bold=True),dict(t='نقيس الفرق الخام، ثم نقارن طلاباً متشابهين في المدرستين لعزل أثر المدرسة.',size=16,col=GREY)])
# 3 source
s=slide('02 · مصدر البيانات','بيانات حقيقية ومفتوحة من مستودع UCI')
rows=[('المصدر','UCI Machine Learning Repository — Student Performance'),('المؤلفون','P. Cortez & A. Silva (2008)، جامعة منهو، البرتغال'),('الرابط','archive.ics.uci.edu/dataset/320/student+performance'),('الترخيص','CC BY 4.0 — مسموح الاستخدام مع ذكر المصدر'),('النطاق','طلاب مادة اللغة البرتغالية في مدرستين: GP و MS (2005–2006)'),('الخصوصية','بيانات مجهولة الهوية، وحذفنا الأعمدة الحساسة')]
for i,(a,b) in enumerate(rows):
    y=Inches(1.95)+i*Inches(.62)
    txt(s,Inches(9.6),y,Inches(3.0),Inches(.5),a,16,TEAL,True); txt(s,Inches(.7),y,Inches(8.8),Inches(.5),b,17)
card(s,Inches(.7),Inches(5.75),Inches(3.7),Inches(1.2),'649','سجل (طالب)',NAVY)
card(s,Inches(4.8),Inches(5.75),Inches(3.7),Inches(1.2),'33 ← 30','عموداً: أصلية ← بعد التجهيز',NAVY)
card(s,Inches(8.9),Inches(5.75),Inches(3.7),Inches(1.2),'0 – 20','مقياس الدرجات (النجاح ≥ 10)',NAVY)
# 4 cleaning
s=slide('03 · الفحص والتنظيف في Excel','ماذا وجدنا وماذا فعلنا')
steps=[('فحص الفراغات والتكرار','0 قيم فارغة · 0 صفوف مكررة — تم التحقق قبل أي تحليل'),('تنسيق الأرقام','درجتا الفترتين G1 و G2 مخزنتان كنص ← حُوّلتا إلى أرقام'),('القيم المنطقية','كل الدرجات ضمن 0–20، والعمر 15–22، والغياب ضمن المعقول'),('حالة خاصة: درجة نهائية = 0','15 طالباً (14 منهم في MS) لم يؤدّوا الاختبار النهائي ← عمود "حالة الإكمال" واستبعادهم من المتوسطات'),('الخصوصية','حذف 14 عموداً حساساً أو خارج السؤال (الصحة، الكحول، العلاقات، الحالة الأسرية...)'),('أعمدة مشتقة وترجمة','النتيجة، فئة الأداء، فئة الغياب، الإنذار المبكر + تسميات عربية بدل الرموز')]
for i,(a,b) in enumerate(steps):
    col=i%2; row=i//2; x=Inches(6.75) if col==0 else Inches(.7); y=Inches(1.95)+row*Inches(1.6)
    rect(s,x,y,Inches(5.85),Inches(1.4),SAND,MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0]=.08
    rect(s,x+Inches(5.75),y+Inches(.25),Inches(.08),Inches(.9),CORAL if i==3 else TEAL)
    txt(s,x+Inches(.25),y+Inches(.18),Inches(5.3),Inches(1.2),[dict(t=a,size=17,bold=True),dict(t=b,size=14,col=GREY)])
txt(s,Inches(.7),Inches(6.75),Inches(11.9),Inches(.3),'التوثيق الكامل في ورقة "سجل التنظيف" داخل ملف Excel · التحويلات النهائية في Power Query (تعيين الأنواع)',12,GREY)
# 5 KPIs
s=slide('04 · المؤشرات','المؤشرات التي تجيب عن السؤال')
k=[('متوسط الدرجة النهائية','AVERAGE على المكملين'),('نسبة النجاح','الدرجة ≥ 10'),('نسبة عدم الإكمال','الدرجة النهائية = 0'),('نسبة ذوي الرسوب السابق','تركيبة الطلاب'),('المتوسط لطلاب متشابهين','بلا رسوب / طامحون للتعليم العالي'),('مؤشر الإنذار المبكر','درجة الفترة 1 < 10')]
for i,(a,b) in enumerate(k):
    col=i%3; row=i//3; x=Inches(8.75)-col*Inches(4.0); y=Inches(2.0)+row*Inches(2.2)
    rect(s,x,y,Inches(3.85),Inches(1.9),SAND,MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0]=.08
    txt(s,x+Inches(.25),y+Inches(.3),Inches(3.35),Inches(1.5),[dict(t=f'0{i+1}',size=14,col=TEAL,bold=True),dict(t=a,size=19,bold=True),dict(t=b,size=13,col=GREY)])
txt(s,Inches(.7),Inches(6.6),Inches(11.9),Inches(.4),'محسوبة بمعادلات حيّة في ورقة "المؤشرات" (COUNTIFS / AVERAGEIFS) ومكررة كمقاييس DAX في Power BI',12,GREY)
# 6 insight1
s=slide('Insight 1','الفجوة حقيقية: MS أقل بـ 1.25 درجة، ونجاحها أقل بـ 18 نقطة')
pic(s,'1_gap.png',Inches(.9),Inches(1.9),Inches(11.5))
txt(s,Inches(.7),Inches(6.15),Inches(11.9),Inches(.8),f'متوسط GP {G["avg"]:.2f} مقابل MS {M["avg"]:.2f} · النجاح {pct(G["pr"])} مقابل {pct(M["pr"])} · وفوق ذلك {pct(M["nc"])} من طلاب MS لم يؤدّوا الاختبار النهائي أصلاً مقابل {pct(G["nc"])} في GP',15,GREY)
# 7 insight2
s=slide('Insight 2','جزء من الفجوة سببه الطلاب: MS تستقبل طلاباً بتحديات أكبر')
pic(s,'2_composition.png',Inches(.7),Inches(1.8),Inches(7.7))
txt(s,Inches(8.7),Inches(1.95),Inches(3.9),Inches(4.5),[dict(t='الرسوب السابق أقوى عامل',size=18,bold=True,col=CORAL),dict(t=f'طالب بلا رسوب سابق متوسطه {K["f0"]:.1f}، ومن رسب مرة واحدة ينخفض إلى {K["f1"]:.1f}',size=15,col=GREY),dict(t='ونسبة ذوي الرسوب السابق في MS ضعف GP',size=15,col=GREY),dict(t=f'{pct(M["fail"])} مقابل {pct(G["fail"])}',size=26,bold=True,col=NAVY)])
pic(s,'3_failures.png',Inches(8.7),Inches(4.6),Inches(3.9))
# 8 insight3
s=slide('Insight 3','لكن المدرسة تصنع فرقاً: الفجوة تبقى عند مقارنة طلاب متشابهين')
pic(s,'4_like_for_like.png',Inches(.7),Inches(1.8),Inches(7.9))
txt(s,Inches(8.9),Inches(1.95),Inches(3.7),Inches(4.8),[dict(t='طلاب بلا أي رسوب سابق',size=16,bold=True,col=TEAL),dict(t=f'GP {G["avg0"]:.2f}  ·  MS {M["avg0"]:.2f}',size=20,bold=True),dict(t=f'ونسبة نجاحهم {pct(G["pr0"])} مقابل {pct(M["pr0"])}',size=14,col=GREY),dict(t='التحقق الإضافي',size=16,bold=True,col=TEAL),dict(t='بعد ضبط الرسوب والطموح والمذاكرة والسكن وتعليم الأم والجنس والغياب (انحدار خطي) تبقى فجوة ≈ 0.8 درجة من أصل 1.25 — أي أن نحو ثلثي الفجوة لا تفسره خصائص الطلاب',size=14,col=GREY)])
# 9 insight4
s=slide('Insight 4','الفترة الأولى تكشف المتعثرين مبكراً — وهم في MS أكثر')
pic(s,'5_early_warning.png',Inches(.7),Inches(1.8),Inches(6.6))
txt(s,Inches(7.7),Inches(2.0),Inches(4.9),Inches(4.6),[dict(t=f'{pct(K["ew_fail"])}',size=44,bold=True,col=CORAL),dict(t=f'من الطلاب الذين درجتهم في الفترة 1 أقل من 10 رسبوا في النهاية ({K["ew_n"]} طالباً)، مقابل {pct(K["nw_fail"])} فقط لغيرهم',size=16,col=GREY),dict(t=f'الارتباط بين درجة الفترة 1 والنهائية = {K["corr"]:.2f}',size=16,bold=True),dict(t=f'{pct(M["warn"])} من طلاب MS في منطقة الإنذار بعد الفترة الأولى، مقابل {pct(G["warn"])} في GP',size=16,bold=True,col=NAVY)])
# 10 dashboard
s=slide('05 · لوحة Power BI','لوحة تفاعلية بصفحتين ومرشحات مترابطة')
rect(s,Inches(4.6),Inches(1.85),Inches(8.0),Inches(4.9),SAND,MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0]=.04
txt(s,Inches(4.6),Inches(3.9),Inches(8.0),Inches(.8),'[ لقطة شاشة اللوحة ]',22,GREY,align=PP_ALIGN.CENTER)
txt(s,Inches(.7),Inches(1.95),Inches(3.6),Inches(4.8),[dict(t='الصفحة 1: الصورة العامة',size=16,bold=True,col=TEAL),dict(t='بطاقات: المتوسط، النجاح، عدم الإكمال · مقارنة المدرستين · توزيع فئات الأداء',size=13,col=GREY),dict(t='الصفحة 2: لماذا؟',size=16,bold=True,col=TEAL),dict(t='المتوسط حسب الرسوب السابق والطموح والمذاكرة · مصفوفة الإنذار المبكر',size=13,col=GREY),dict(t='المرشحات',size=16,bold=True,col=CORAL),dict(t='المدرسة · الجنس · السكن · الرسوب السابق · الطموح للتعليم العالي — كلها تفلتر كل الرسوم',size=13,col=GREY)])
# 11 recommendation
s=slide('06 · التوصية','توصية عملية واحدة لقيادة مدرسة MS')
rect(s,Inches(.7),Inches(1.95),Inches(11.9),Inches(2.1),NAVY,MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0]=.08
txt(s,Inches(1.0),Inches(2.2),Inches(11.3),Inches(1.7),[dict(t='برنامج إنذار مبكر بعد الفترة الأولى',size=28,bold=True,col=WHITE),dict(t='كل طالب درجته في الفترة 1 أقل من 10 أو لديه رسوب سابق يدخل خطة دعم أكاديمي فورية خلال الفترة الثانية، مع متابعة حضوره للاختبار النهائي.',size=17,col=RGBColor.from_string('D6DAE3'))])
why=[('لماذا الفترة الأولى؟',f'نصف من يقعون تحت 10 فيها يرسبون في النهاية ({pct(K["ew_fail"])})'),('لماذا MS؟',f'{pct(M["warn"])} من طلابها في منطقة الإنذار، و{pct(M["nc"])} لم يكملوا الاختبار'),('لماذا داخل المدرسة؟','الفجوة تبقى بين طلاب متشابهين، فالحل ليس فقط في نوعية الطلاب'),('كيف نقيس النجاح؟',f'رفع نسبة النجاح في MS من {pct(M["pr"])} نحو مستوى GP، وخفض عدم الإكمال')]
for i,(a,b) in enumerate(why):
    x=Inches(9.65)-i*Inches(2.98)
    txt(s,x,Inches(4.4),Inches(2.8),Inches(2.3),[dict(t=a,size=16,bold=True,col=TEAL),dict(t=b,size=14,col=GREY)])
# 12 limits + close
s=slide('07 · حدود التحليل والخلاصة','ما نعرفه وما لا نعرفه')
txt(s,Inches(6.9),Inches(1.95),Inches(5.7),Inches(4.5),[dict(t='حدود التحليل',size=18,bold=True,col=CORAL),dict(t='• مدرستان فقط وسنة دراسية واحدة (2005–2006) في البرتغال',size=15,col=GREY),dict(t='• بيانات ارتباطية: تُظهر العلاقة لا السببية المؤكدة',size=15,col=GREY),dict(t='• لا تتوفر بيانات عن المعلمين أو الموارد لتفسير سبب فجوة المدرسة',size=15,col=GREY)])
txt(s,Inches(.7),Inches(1.95),Inches(5.7),Inches(4.5),[dict(t='الخلاصة',size=18,bold=True,col=TEAL),dict(t='نعم، المدرسة تصنع الفرق — لكن ليس وحدها.',size=22,bold=True),dict(t='نحو ثلث الفجوة يفسره اختلاف الطلاب (الرسوب السابق، الطموح، البيئة)، ونحو الثلثين يبقى بين طلاب متشابهين. ودرجة الفترة الأولى أوضح إشارة للتدخل في الوقت المناسب.',size=16,col=GREY)])
txt(s,Inches(.7),Inches(6.4),Inches(11.9),Inches(.4),'المصدر: Cortez, P. & Silva, A. (2008). Student Performance [Dataset]. UCI Machine Learning Repository. doi.org/10.24432/C5TG7T',11,GREY)
p.save('out/AlFarq_Presentation.pptx'); print('ok')
