import pandas as pd, numpy as np, json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
G='AlFarq'; O='out/'
NAVY='1F2A44'; TEAL='2A9D8F'; CORAL='E76F51'; SAND='F7F5F0'; GREY='8A8F98'
raw=pd.read_csv('raw/student-por.csv',sep=';')
log=[]
log.append(('فحص الحجم','649 سجل × 33 عمود','—','649'))
log.append(('القيم الفارغة','لا توجد قيم فارغة في أي عمود (0)','لا يلزم إجراء','649'))
log.append(('السجلات المكررة','لا توجد صفوف مكررة (0)','لا يلزم إجراء','649'))
log.append(('تنسيق الأرقام','G1 و G2 مخزنة كنص بين علامات تنصيص في الملف الأصلي','تحويلها إلى أرقام صحيحة','649'))
log.append(('النطاقات','الدرجات خارج 0–20؟ لا. الغياب 0–32، العمر 15–22: ضمن المنطق','لا يلزم إجراء','649'))
d=raw.copy()
for c in ['G1','G2','G3']: d[c]=pd.to_numeric(d[c])
z=(d.G3==0)
log.append(('درجة نهائية = 0',f'{z.sum()} طالباً درجتهم النهائية صفر ({(z&(d.school=="MS")).sum()} منهم في مدرسة MS) مع درجات سابقة غير صفرية غالباً، ما يدل على عدم أداء الاختبار النهائي وليس درجة فعلية','الاحتفاظ بهم مع عمود "حالة الإكمال" = لم يكمل، واستبعادهم من متوسطات الدرجات ونسب النجاح','649'))
drop=['romantic','Dalc','Walc','health','Pstatus','guardian','famrel','freetime','goout','nursery','Fjob','Mjob','famsize','Fedu']
log.append(('حماية الخصوصية','أعمدة حساسة أو شخصية: العلاقات العاطفية، استهلاك الكحول، الصحة، الحالة الأسرية','حذف '+str(len(drop))+' أعمدة (حساسة أو خارج نطاق السؤال)','649'))
d=d.drop(columns=drop)
yn={'yes':'نعم','no':'لا'}
out=pd.DataFrame({
 'رقم الطالب':[f'S{i:03d}' for i in range(1,len(d)+1)],
 'المدرسة':d.school.map({'GP':'GP — Gabriel Pereira','MS':'MS — Mousinho da Silveira'}),
 'رمز المدرسة':d.school,
 'الجنس':d.sex.map({'F':'أنثى','M':'ذكر'}),'العمر':d.age,
 'السكن':d.address.map({'U':'حضري','R':'ريفي'}),
 'تعليم الأم':d.Medu.map({0:'لا يوجد',1:'ابتدائي',2:'متوسط',3:'ثانوي',4:'جامعي'}),'تعليم الأم (رقم)':d.Medu,
 'سبب اختيار المدرسة':d.reason.map({'home':'القرب من المنزل','reputation':'سمعة المدرسة','course':'البرنامج الدراسي','other':'أخرى'}),
 'وقت التنقل':d.traveltime.map({1:'أقل من 15 د',2:'15–30 د',3:'30–60 د',4:'أكثر من ساعة'}),
 'وقت المذاكرة الأسبوعي':d.studytime.map({1:'أقل من ساعتين',2:'2–5 ساعات',3:'5–10 ساعات',4:'أكثر من 10'}),'وقت المذاكرة (رقم)':d.studytime,
 'رسوب سابق (عدد)':d.failures,'لديه رسوب سابق':np.where(d.failures>0,'نعم','لا'),
 'دعم مدرسي إضافي':d.schoolsup.map(yn),'دعم أسري':d.famsup.map(yn),'دروس خصوصية مدفوعة':d.paid.map(yn),
 'أنشطة لا صفية':d.activities.map(yn),'يطمح للتعليم العالي':d.higher.map(yn),'إنترنت بالمنزل':d.internet.map(yn),
 'الغياب (أيام)':d.absences,
 'فئة الغياب':pd.cut(d.absences,[-1,0,5,10,100],labels=['بدون غياب','1–5','6–10','أكثر من 10']).astype(str),
 'درجة الفترة 1':d.G1,'درجة الفترة 2':d.G2,'الدرجة النهائية':d.G3,
 'حالة الإكمال':np.where(d.G3==0,'لم يكمل','أكمل'),
})
done=out['حالة الإكمال']=='أكمل'
out['النتيجة']=np.where(~done,'لم يكمل',np.where(out['الدرجة النهائية']>=10,'ناجح','راسب'))
out['فئة الأداء']=np.where(~done,'لم يكمل',pd.cut(out['الدرجة النهائية'],[0,9,13,15,20],labels=['ضعيف (<10)','مقبول (10–13)','جيد (14–15)','ممتاز (16–20)']).astype(str))
out['إنذار مبكر (الفترة 1 < 10)']=np.where(out['درجة الفترة 1']<10,'نعم','لا')
log.append(('أعمدة مشتقة','إضافة: حالة الإكمال، النتيجة (نجاح ≥ 10 من 20)، فئة الأداء، فئة الغياب، لديه رسوب سابق، إنذار مبكر (الفترة 1 < 10)','لدعم المؤشرات والمرشحات في Power BI','649'))
log.append(('ترجمة الرموز','القيم المرمّزة (U/R, yes/no, 1–4 ...) غير مفهومة للجمهور','تحويلها لتسميات عربية مع إبقاء الأعمدة الرقمية للحساب','649'))
log.append(('النتيجة النهائية',f'{len(out)} سجل × {out.shape[1]} عموداً','الملف الجاهز للتحليل (ورقة البيانات)',str(len(out))))
out.to_csv(O+'clean_data.csv',index=False,encoding='utf-8-sig')

# ---------- KPIs (python, for slides) ----------
c=out[done]; K={}
for s in ['GP','MS']:
    a=out[out['رمز المدرسة']==s]; b=c[c['رمز المدرسة']==s]
    K[s]=dict(n=len(a),avg=b['الدرجة النهائية'].mean(),pr=(b['النتيجة']=='ناجح').mean(),nc=(a['حالة الإكمال']=='لم يكمل').mean(),
      fail=(b['لديه رسوب سابق']=='نعم').mean(),rural=(b['السكن']=='ريفي').mean(),hi=(b['يطمح للتعليم العالي']=='نعم').mean(),
      avg0=b[b['رسوب سابق (عدد)']==0]['الدرجة النهائية'].mean(),pr0=(b[b['رسوب سابق (عدد)']==0]['النتيجة']=='ناجح').mean(),
      avgF=b[b['رسوب سابق (عدد)']>0]['الدرجة النهائية'].mean(),avgHY=b[b['يطمح للتعليم العالي']=='نعم']['الدرجة النهائية'].mean(),
      avgHN=b[b['يطمح للتعليم العالي']=='لا']['الدرجة النهائية'].mean(),warn=(b['إنذار مبكر (الفترة 1 < 10)']=='نعم').mean())
ew=c[c['إنذار مبكر (الفترة 1 < 10)']=='نعم']; K['ew_fail']=(ew['النتيجة']=='راسب').mean(); K['ew_n']=len(ew)
nw=c[c['إنذار مبكر (الفترة 1 < 10)']=='لا']; K['nw_fail']=(nw['النتيجة']=='راسب').mean()
K['corr']=c[['درجة الفترة 1','الدرجة النهائية']].corr().iloc[0,1]
for k in [0,1,2,3]:
    K[f'f{k}']=c[c['رسوب سابق (عدد)']==k]['الدرجة النهائية'].mean()
json.dump(K,open(O+'kpis.json','w'),ensure_ascii=False,indent=1,default=float); print(json.dumps(K,ensure_ascii=False,default=lambda x:round(float(x),3)))

# ---------- Excel ----------
wb=Workbook(); hf=Font(name='Tajawal',bold=True,color='FFFFFF'); hfill=PatternFill('solid',fgColor=NAVY)
thin=Border(bottom=Side(style='thin',color='DDDDDD'))
def head(ws,row,cols):
    for i,v in enumerate(cols,1):
        x=ws.cell(row,i,v); x.font=hf; x.fill=hfill; x.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
ws=wb.active; ws.title='عن المشروع'; ws.sheet_view.rightToLeft=True
rows=[('هل المدرسة تصنع الفرق؟ — تحليل العوامل المرتبطة بالأداء الأكاديمي',),('',),
('الفريق','الليدر: عبدالعزيز المطرفي · أنس شقدار · عبدالملك خياط'),
('السؤال التحليلي','هل يرجع فرق الأداء بين المدرستين إلى المدرسة نفسها، أم إلى خصائص الطلاب الملتحقين بها؟'),
('الجهة المستفيدة','إدارة التعليم وقيادة مدرسة MS (المدرسة الأقل أداءً)'),
('مصدر البيانات','UCI Machine Learning Repository — Student Performance (Cortez & Silva, 2008)'),
('رابط المصدر','https://archive.ics.uci.edu/dataset/320/student+performance'),
('DOI','https://doi.org/10.24432/C5TG7T'),
('الترخيص','CC BY 4.0 — يسمح بالاستخدام وإعادة النشر مع ذكر المصدر'),
('الملف المستخدم','student-por.csv (مادة اللغة البرتغالية، 649 طالباً، مدرستان ثانويتان في البرتغال، 2005–2006)'),
('الخصوصية','البيانات مجهولة الهوية أصلاً، وحذفنا الأعمدة الحساسة (الصحة، الكحول، العلاقات، الحالة الأسرية)'),
('مقياس الدرجات','من 0 إلى 20 — النجاح ≥ 10'),
('أوراق الملف','البيانات · سجل التنظيف · قاموس البيانات · المؤشرات')]
for r in rows: ws.append(r)
ws['A1'].font=Font(name='Tajawal',bold=True,size=16,color=NAVY)
for r in range(3,len(rows)+1):
    ws.cell(r,1).font=Font(name='Tajawal',bold=True,color=TEAL); ws.cell(r,2).font=Font(name='Tajawal'); ws.cell(r,2).alignment=Alignment(wrap_text=True,vertical='top')
ws.column_dimensions['A'].width=22; ws.column_dimensions['B'].width=95
# data
ws=wb.create_sheet('البيانات'); ws.sheet_view.rightToLeft=True
head(ws,1,list(out.columns))
for r in out.itertuples(index=False): ws.append(list(r))
for i,col in enumerate(out.columns,1): ws.column_dimensions[get_column_letter(i)].width=max(12,min(28,len(col)+6))
ws.freeze_panes='B2'; ws.auto_filter.ref=ws.dimensions; ws.row_dimensions[1].height=32
from openpyxl.worksheet.table import Table, TableStyleInfo
N=len(out)+1; last=get_column_letter(out.shape[1])
t=Table(displayName='StudentsData',ref=f'A1:{last}{N}'); t.tableStyleInfo=TableStyleInfo(name='TableStyleLight9',showRowStripes=True); ws.add_table(t)
# log
ws=wb.create_sheet('سجل التنظيف'); ws.sheet_view.rightToLeft=True
head(ws,1,['#','الخطوة','ما وجدناه','الإجراء','عدد السجلات بعدها'])
for i,l in enumerate(log,1):
    ws.append([i,*l])
    for j in range(1,6): ws.cell(i+1,j).alignment=Alignment(wrap_text=True,vertical='top'); ws.cell(i+1,j).font=Font(name='Tajawal')
for col,w in zip('ABCDE',[5,18,60,50,16]): ws.column_dimensions[col].width=w
ws.append([]); ws.append(['','الأعمدة المحذوفة',', '.join(drop)])
# dictionary
ws=wb.create_sheet('قاموس البيانات'); ws.sheet_view.rightToLeft=True
head(ws,1,['العمود','الوصف','العمود الأصلي'])
dic=[('رقم الطالب','معرّف مضاف للتحليل (لا يدل على هوية)','—'),('المدرسة / رمز المدرسة','GP أو MS','school'),('الجنس','أنثى/ذكر','sex'),('العمر','15–22','age'),('السكن','حضري/ريفي','address'),('تعليم الأم','0 لا يوجد … 4 جامعي','Medu'),('سبب اختيار المدرسة','','reason'),('وقت التنقل','من المنزل للمدرسة','traveltime'),('وقت المذاكرة الأسبوعي','4 فئات','studytime'),('رسوب سابق (عدد)','عدد مرات الرسوب السابقة (3 تعني 3 فأكثر)','failures'),('دعم مدرسي إضافي','','schoolsup'),('دعم أسري','','famsup'),('دروس خصوصية مدفوعة','','paid'),('أنشطة لا صفية','','activities'),('يطمح للتعليم العالي','','higher'),('إنترنت بالمنزل','','internet'),('الغياب (أيام)','0–93 في الأصل','absences'),('درجة الفترة 1 / 2','0–20','G1 / G2'),('الدرجة النهائية','0–20 (الهدف)','G3'),('حالة الإكمال / النتيجة / فئة الأداء / فئة الغياب / إنذار مبكر','أعمدة مشتقة — انظر سجل التنظيف','مشتق')]
for x in dic: ws.append(x)
for col,w in zip('ABC',[40,55,16]): ws.column_dimensions[col].width=w
# KPIs with live formulas
ws=wb.create_sheet('المؤشرات'); ws.sheet_view.rightToLeft=True
head(ws,1,['المؤشر','GP','MS','الفرق (GP − MS)'])
D="'البيانات'!"; col={c:get_column_letter(i+1) for i,c in enumerate(out.columns)}
R=lambda c:f"{D}${col[c]}$2:${col[c]}${N}"
sc,st,g3=R('رمز المدرسة'),R('حالة الإكمال'),R('الدرجة النهائية')
def f(kind,s):
    q=f'"{s}"'
    return {
    'n':f'=COUNTIFS({sc},{q})',
    'avg':f'=AVERAGEIFS({g3},{sc},{q},{st},"أكمل")',
    'pr':f'=COUNTIFS({sc},{q},{R("النتيجة")},"ناجح")/COUNTIFS({sc},{q},{st},"أكمل")',
    'nc':f'=COUNTIFS({sc},{q},{st},"لم يكمل")/COUNTIFS({sc},{q})',
    'fail':f'=COUNTIFS({sc},{q},{st},"أكمل",{R("لديه رسوب سابق")},"نعم")/COUNTIFS({sc},{q},{st},"أكمل")',
    'rural':f'=COUNTIFS({sc},{q},{st},"أكمل",{R("السكن")},"ريفي")/COUNTIFS({sc},{q},{st},"أكمل")',
    'hi':f'=COUNTIFS({sc},{q},{st},"أكمل",{R("يطمح للتعليم العالي")},"نعم")/COUNTIFS({sc},{q},{st},"أكمل")',
    'avg0':f'=AVERAGEIFS({g3},{sc},{q},{st},"أكمل",{R("رسوب سابق (عدد)")},0)',
    'pr0':f'=COUNTIFS({sc},{q},{R("النتيجة")},"ناجح",{R("رسوب سابق (عدد)")},0)/COUNTIFS({sc},{q},{st},"أكمل",{R("رسوب سابق (عدد)")},0)',
    'avgHY':f'=AVERAGEIFS({g3},{sc},{q},{st},"أكمل",{R("يطمح للتعليم العالي")},"نعم")',
    'warn':f'=COUNTIFS({sc},{q},{st},"أكمل",{R("إنذار مبكر (الفترة 1 < 10)")},"نعم")/COUNTIFS({sc},{q},{st},"أكمل")',
    }[kind]
names=[('n','عدد الطلاب','0'),('avg','متوسط الدرجة النهائية (من 20)','0.00'),('pr','نسبة النجاح','0.0%'),('nc','نسبة عدم إكمال الاختبار النهائي','0.0%'),('fail','نسبة الطلاب ذوي رسوب سابق','0.0%'),('rural','نسبة طلاب الريف','0.0%'),('hi','نسبة الطامحين للتعليم العالي','0.0%'),('avg0','متوسط الدرجة — طلاب بلا رسوب سابق','0.00'),('pr0','نسبة النجاح — طلاب بلا رسوب سابق','0.0%'),('avgHY','متوسط الدرجة — الطامحون للتعليم العالي','0.00'),('warn','نسبة من درجتهم في الفترة 1 أقل من 10','0.0%')]
for i,(k,lab,fmt) in enumerate(names,2):
    ws.cell(i,1,lab).font=Font(name='Tajawal',bold=True)
    ws.cell(i,2,f(k,'GP')); ws.cell(i,3,f(k,'MS')); ws.cell(i,4,f'=B{i}-C{i}')
    for j in (2,3,4): ws.cell(i,j).number_format=fmt; ws.cell(i,j).font=Font(name='Tajawal'); ws.cell(i,j).alignment=Alignment(horizontal='center')
ws.column_dimensions['A'].width=45
for x in 'BCD': ws.column_dimensions[x].width=16
i+=2; ws.cell(i,1,'إنذار مبكر (كل الطلاب المكملين)').font=Font(name='Tajawal',bold=True,color=CORAL)
ws.cell(i+1,1,'نسبة الرسوب لمن درجته في الفترة 1 < 10'); ws.cell(i+1,2,f'=COUNTIFS({R("إنذار مبكر (الفترة 1 < 10)")},"نعم",{R("النتيجة")},"راسب")/COUNTIFS({R("إنذار مبكر (الفترة 1 < 10)")},"نعم",{st},"أكمل")')
ws.cell(i+2,1,'نسبة الرسوب لمن درجته في الفترة 1 ≥ 10'); ws.cell(i+2,2,f'=COUNTIFS({R("إنذار مبكر (الفترة 1 < 10)")},"لا",{R("النتيجة")},"راسب")/COUNTIFS({R("إنذار مبكر (الفترة 1 < 10)")},"لا",{st},"أكمل")')
for r in (i+1,i+2): ws.cell(r,2).number_format='0.0%'
wb.save(O+f'{G}_Data.xlsx'); print('xlsx ok')
