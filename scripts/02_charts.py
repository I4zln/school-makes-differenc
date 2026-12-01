import json, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, arabic_reshaper
from bidi.algorithm import get_display
from matplotlib import font_manager as fm
fm.fontManager.addfont('/root/.fonts/Vazirmatn.ttf')
plt.rcParams.update({'font.family':'Vazirmatn','font.size':15,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#BBBBBB','figure.facecolor':'white','axes.facecolor':'white'})
A=lambda s:s
K=json.load(open('out/kpis.json')); T,C,N,Gr='#2A9D8F','#E76F51','#1F2A44','#C9CCD1'
def save(n): plt.tight_layout(); plt.savefig(f'out/charts/{n}.png',dpi=200); plt.close()
def bars(ax,labels,vals,cols,fmt):
    b=ax.bar(labels,vals,color=cols,width=.55)
    for r,v in zip(b,vals): ax.text(r.get_x()+r.get_width()/2,r.get_height(),fmt(v),ha='center',va='bottom',fontsize=16,fontweight='bold',color=N)
    ax.set_yticks([]); ax.tick_params(axis='x',length=0)
# 1 gap
fig,ax=plt.subplots(1,3,figsize=(12,4.2))
for a,(k,t,fm_) in zip(ax,[('avg','متوسط الدرجة النهائية (من 20)',lambda v:f'{v:.2f}'),('pr','نسبة النجاح',lambda v:f'{v*100:.1f}%'),('nc','عدم إكمال الاختبار النهائي',lambda v:f'{v*100:.1f}%')]):
    bars(a,['GP','MS'],[K['GP'][k],K['MS'][k]],[T,C],fm_); a.set_title(A(t),fontsize=15,color=N,pad=22); a.set_ylim(0,max(K['GP'][k],K['MS'][k])*1.15)
save('1_gap')
# 2 composition
fig,ax=plt.subplots(figsize=(11,4.6)); import numpy as np
labs=['لديهم رسوب سابق','من الريف','لا يطمحون للتعليم العالي','درجة الفترة 1 أقل من 10']
g=[K['GP']['fail'],K['GP']['rural'],1-K['GP']['hi'],K['GP']['warn']]; m=[K['MS']['fail'],K['MS']['rural'],1-K['MS']['hi'],K['MS']['warn']]
x=np.arange(4); w=.36
for off,v,c,l in [(-w/2,g,T,'GP'),(w/2,m,C,'MS')]:
    b=ax.bar(x+off,v,w,color=c,label=l)
    for r,vv in zip(b,v): ax.text(r.get_x()+r.get_width()/2,vv,f'{vv*100:.0f}%',ha='center',va='bottom',fontsize=13,color=N)
ax.set_xticks(x,[A(s) for s in labs]); ax.set_yticks([]); ax.legend(frameon=False); ax.tick_params(axis='x',length=0); save('2_composition')
# 3 failures
fig,ax=plt.subplots(figsize=(8,4.4)); bars(ax,[A('0'),A('1'),A('2'),A('3+')],[K['f0'],K['f1'],K['f2'],K['f3']],[T,C,C,C],lambda v:f'{v:.1f}')
ax.set_xlabel(A('عدد مرات الرسوب السابق'),color=N); ax.set_ylim(0,15); save('3_failures')
# 4 like-for-like
fig,ax=plt.subplots(figsize=(11,4.6))
labs=['كل الطلاب','بلا رسوب سابق','الطامحون للتعليم العالي','لا يطمحون للتعليم العالي']
g=[K['GP']['avg'],K['GP']['avg0'],K['GP']['avgHY'],K['GP']['avgHN']]; m=[K['MS']['avg'],K['MS']['avg0'],K['MS']['avgHY'],K['MS']['avgHN']]
for off,v,c,l in [(-w/2,g,T,'GP'),(w/2,m,C,'MS')]:
    b=ax.bar(x+off,v,w,color=c,label=l)
    for r,vv in zip(b,v): ax.text(r.get_x()+r.get_width()/2,vv,f'{vv:.1f}',ha='center',va='bottom',fontsize=13,color=N)
ax.set_xticks(x,[A(s) for s in labs]); ax.set_yticks([]); ax.set_ylim(0,15); ax.legend(frameon=False,loc='upper right'); ax.tick_params(axis='x',length=0); save('4_like_for_like')
# 5 early warning
fig,ax=plt.subplots(figsize=(8,4.4)); bars(ax,[A('درجة الفترة 1 ≥ 10'),A('درجة الفترة 1 < 10')],[K['nw_fail'],K['ew_fail']],[Gr,C],lambda v:f'{v*100:.1f}%')
ax.set_title(A('نسبة الرسوب في النهاية'),color=N); save('5_early_warning')
