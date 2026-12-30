"""python3 bench.py <label> [reps] [flows]: asks the same questions, checks the figures, writes seconds, calls and tokens per step."""
import json,sys,time,re,urllib.request,collections,datetime as dt,pathlib
BASE='http://localhost:3800'; HERE=pathlib.Path(__file__).parent; TEL=HERE.parent.parent/'apphost/.aspire/telemetry/assistant.jsonl'
LABEL=sys.argv[1]; REPS=int(sys.argv[2]) if len(sys.argv)>2 else 1; ALL='fact,chart,playbook,options,open,long'; FLOWS=(sys.argv[3] if len(sys.argv)>3 else ALL).split(',')
H={'Content-Type':'application/json','X-Organization-Id':'northgate-health','X-User-Id':'maya','X-User-Role':'editor'}
def call(p,b): return urllib.request.urlopen(urllib.request.Request(BASE+p,method='POST',headers=H,data=json.dumps(b).encode()),timeout=900)
def ctx(c,an):
    x={'page':{'path':f'/conversations/{c}','label':'Conversation','kind':'conversation'}}
    if an: x['item']={'id':an,'kind':'analysis','label':'Open analysis'}
    return x
def new():
    d=json.load(call('/conversations',{'origin':{'path':'/','label':'Home'}})); return d.get('id') or d['conversationId']
now=lambda:dt.datetime.now(dt.timezone.utc)
rows=[]
def step(flow,name,path,body,want=()):
    """want: patterns the answer must hold, thousands separators ignored."""
    t0=time.time(); begin=now(); ev=[]; kind=None
    with call(path,body) as r:
        for raw in r:
            l=raw.decode().rstrip('\n')
            if l.startswith('event:'): kind=l[6:].strip()
            elif l.startswith('data:'):
                try: d=json.loads(l[5:])
                except ValueError: d={}
                ev.append((time.time()-t0,kind,d))
    sec=time.time()-t0; text=''.join(d.get('delta','') for _,k,d in ev if k=='text'); flat=re.sub(r'(?<=\d),(?=\d{3})','',text)
    first=lambda f:next((round(t,1) for t,k,d in ev if f(k,d)),None)
    tools=[d.get('name') for _,k,d in ev if k=='tool.started']; fails=[d.get('name') for _,k,d in ev if k=='tool.failed']
    ids=[d['id'] for _,k,d in ev if k=='turn']
    row=dict(flow=flow,step=name,sec=round(sec,1),page=first(lambda k,d:(d.get('check') or {}).get('passed')),options=first(lambda k,d:k=='options'),firstText=first(lambda k,d:k=='text'),
      begin=begin.isoformat(),end=now().isoformat(),right=all(re.search(w,flat,re.I) for w in want) if want else None,end_kind=ev[-1][1] if ev else None,tools=tools,fails=fails,answer=text,turn=ids[0] if ids else None,previews=sum(k=='preview' for _,k,_ in ev))
    rows.append(row); print(LABEL,flow,name,f"{sec:.1f}s",'page',row['page'],'options',row['options'],'right',row['right'],row['end_kind'],'tools',len(tools),'failed',fails,flush=True); return ev
def ask(flow,name,c,text,an=None,want=()): return step(flow,name,f'/conversations/{c}/turns',{'text':text,'context':ctx(c,an)},want)
def analysis(ev):
    m=re.search(r'analysis-[0-9a-f]{12}',json.dumps([d for _,_,d in ev])); return m and m[0]
Q='How many tests are still pending when patients are discharged?'
for r in range(REPS):
  try:
    if 'fact' in FLOWS: ask('fact','ask',new(),'How many lab orders were there in September 2026?',want=[r'\b2734\b'])
    if 'chart' in FLOWS: ask('chart','ask',new(),'Make a bar chart of lab orders by priority',want=[r'\b620[68]\b|\b(70|69\.8)\s?%'])
    if 'open' in FLOWS: ask('open','ask',new(),'Which lab tests are ordered most for women aged 65 or older?',want=[r'Immunoglobulin E',r'Wound culture'])
    if {'playbook','options','long'}&set(FLOWS):
        c=new(); ev=ask('playbook','ask',c,Q,want=[r'\b2196\b']); a=analysis(ev)
        if a: ask('playbook','follow-up',c,'What is the most common test that tends to go on after discharge?',a,[r'Wound culture',r'\b201\b'])
        if a and 'long' in FLOWS:
            for i,q in enumerate(('Which weekday do most of these late results arrive on?','How long do patients usually wait for a late result?','Is wound culture slower than the other tests?','Does it get better or worse month by month?','So which one test should we look at first, and why?')): ask('long',f'turn {i+3}',c,q,a)
        if a and 'options' in FLOWS:
            ev=ask('options','first set',c,'I would like to see some other charts about the most common test, I am not sure which. What could you show me?',a)
            def wait(ev): return next((d for _,k,d in reversed(ev) if k=='paused'),None),next((d for _,k,d in reversed(ev) if k=='options'),None)
            tid=rows[-1]['turn']; p,o=wait(ev)
            if p and o:
                res=lambda n,b:step('options',n,f'/conversations/{c}/turns/{tid}/resume',{**b,'context':ctx(c,a)})
                ev=res('more',{'callId':p['callId'],'more':{'sentence':'More options, more creative ones','chosen':[]}}); p,o=wait(ev)
                if p and o:
                    ids=[x['id'] for s in (o.get('sets') or [o]) for x in s.get('options',[]) if not x.get('notPossible')]
                    res('choose',{'callId':p['callId'],'choice':{'kind':'chosen','ids':ids[-1:]}})
  except Exception as e: print('ERROR',type(e).__name__,e,flush=True)
time.sleep(2)
models=[m for m in map(json.loads,open(TEL)) if m['event']=='assistant.model']
P=lambda s:dt.datetime.fromisoformat(s.replace('Z','+00:00'))
for x in rows:
    ms=[m for m in models if P(x['begin'])<=P(m['startedAt'])<=P(x['end'])]; s=lambda k:sum(m.get(k) or 0 for m in ms)
    x|=dict(calls=len(ms),out=s('outputTokens'),cw=s('cacheWriteTokens'),cr=s('cacheReadTokens'),fresh=s('uncachedInputTokens'),models=sorted({m['model'] for m in ms}),errors=[m.get('errorCode') for m in ms if m['outcome']=='error'],
      first=next((sum(m.get(k) or 0 for k in('cacheWriteTokens','cacheReadTokens','uncachedInputTokens')) for m in ms),0))
out=HERE/f'run-{LABEL}-{int(time.time())}.json'; json.dump(rows,open(out,'w'),indent=1)
print(f"\n{'step':22}{'sec':>6}{'page':>6}{'opts':>6}{'calls':>6}{'start':>8}{'out':>7}{'cwrite':>8}{'cread':>9} right")
for x in rows: print(f"{x['flow']+' '+x['step']:22}{x['sec']:6}{x['page'] or '-':>6}{x['options'] or '-':>6}{x['calls']:6}{x['first']:8}{x['out']:7}{x['cw']:8}{x['cr']:9} {x['right']} {x['errors'] or ''}")
print(out)
