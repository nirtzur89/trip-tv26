# Writes the plan from plan_data.py into trip.html (safe to run again after editing the plan).
import json,re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plan_data import P
p='/home/nirtzur89/thailand/trip.html'
s=open(p,encoding='utf-8').read()
DOW=['ב׳','ג׳','ד׳','ה׳','ו׳','ש׳','א׳']
import datetime
def dm(d): y,m,dd=map(int,d.split('-'));return f'{dd}.{m}'
def dow(d): y,m,dd=map(int,d.split('-'));return DOW[datetime.date(y,m,dd).weekday()]
days=[];items=[]
for date,tab,stop,summ,its in P:
    days.append({'date':date,'tab':tab,'stop':stop})
    for i,it in enumerate(its):
        when,name,q,note,fl=it[:5]
        o={'id':f'{date[5:]}-{stop}-{i}','date':date,'tab':tab,'stop':stop,'when':when,'name':name,'q':q,'note':note}
        if 'o' in fl:o['opt']=1
        if 'b' in fl:o['book']=1
        if len(it)>5:o['rec']=it[5]
        items.append(o)
blk='<script type="application/json" id="trip-plan">'+json.dumps({'days':days,'items':items},ensure_ascii=False).replace('</','<\\/')+'</script>\n'
if 'id="trip-plan"' in s:
    s=re.sub(r'<script type="application/json" id="trip-plan">.*?</script>\n',lambda m:blk,s,flags=re.S)
else:
    k=s.index('<script type="application/json" id="trip-live">');s=s[:k]+blk+s[k:]

# day summaries on the stop pages
n=0
for date,tab,stop,summ,its in P:
    if not summ: continue
    a=s.index('<div class="page" id="page-'+tab+'"');nx=s.find('<div class="page" id="page-',a+10);nx=len(s) if nx<0 else nx
    pat=re.compile(r'(<div class="day" data-date="'+date+r'"><h4>.*?</h4><p>)(.*?)(</p>)',re.S)
    seg,c=pat.subn(lambda m:m.group(1)+summ+m.group(3),s[a:nx],count=1)
    assert c==1,(date,tab);s=s[:a]+seg+s[nx:];n+=1
open(p,'w',encoding='utf-8').write(s)
print('days',len(days),'items',len(items),'summaries',n)
