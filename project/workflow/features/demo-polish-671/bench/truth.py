"""The right answers, worked out from the FHIR resources of the sample with no model and no view."""
import json,urllib.request,urllib.parse,collections,datetime as dt,zoneinfo
H={'X-Tenant-ID':'northgate-health'}
def allof(t):
    u=f'http://localhost:5970/{t}?_count=1000'; out={}
    while u:
        b=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=120)); out|={e['resource']['id']:e['resource'] for e in b.get('entry',[])}
        n=next((l['url'] for l in b.get('link',[]) if l['relation']=='next'),None)
        u=n and 'http://localhost:5970'+(lambda p:p.path+'?'+p.query)(urllib.parse.urlsplit(n))
    return out
S=allof('ServiceRequest');P=allof('Patient');E=allof('Encounter');O=allof('Observation');D=allof('DiagnosticReport')
when=lambda s:dt.datetime.fromisoformat(s.replace('Z','+00:00')); name=lambda s:(s['code'].get('text') or s['code']['coding'][0].get('display'))
ok=[s for s in S.values() if s['status'] not in('draft','revoked','entered-in-error')]
print('sizes',len(S),'placed',len(ok),'patients',len(P),'enc',len(E),'obs',len(O),'rep',len(D))
if __name__=='__main__':
    x=next(iter(ok)); print(json.dumps(x)[:1100])
    for l,G in(('all',S.values()),('placed',ok)):
        print(l,'priority',dict(collections.Counter(s.get('priority') for s in G)))
        for z in('UTC','America/New_York','America/Chicago','America/Denver','America/Los_Angeles'): print('  ',z,sorted(collections.Counter(when(s['authoredOn']).astimezone(zoneinfo.ZoneInfo(z)).strftime('%Y-%m') for s in G if s.get('authoredOn')).items()))
        c=collections.Counter()
        for s in G:
            p=P.get(s['subject']['reference'].split('/')[-1])
            if p and p.get('gender')=='female' and p.get('birthDate') and s.get('authoredOn'):
                b,a=p['birthDate'],s['authoredOn']
                if int(a[:4])-int(b[:4])-((a[5:10]<b[5:10]) if len(b)>=10 else 0)>=65: c[name(s)]+=1
        print('  women 65+',c.most_common(6)); print('  tests',collections.Counter(map(name,G)).most_common(4))
    print('category',collections.Counter(c.get('code') for s in S.values() for k in s.get('category',[]) for c in k.get('coding',[])).most_common(6))
