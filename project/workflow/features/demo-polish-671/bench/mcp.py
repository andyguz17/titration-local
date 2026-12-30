"""python3 mcp.py <tool> '<json args>' [chars]: calls one tool of this stack's MCP service."""
import json,sys,urllib.request
H={'Content-Type':'application/json','Accept':'application/json, text/event-stream','X-Organization-Id':'northgate-health','X-User-Id':'maya','X-User-Role':'editor'}
def rpc(m,p,h={}):
    r=urllib.request.urlopen(urllib.request.Request('http://localhost:5960/mcp',headers={**H,**h},data=json.dumps({'jsonrpc':'2.0','id':1,'method':m,'params':p}).encode()))
    t=r.read().decode(); d=[l[5:] for l in t.splitlines() if l.startswith('data:')]; return json.loads(d[-1] if d else t),r.headers.get('mcp-session-id')
_,sid=rpc('initialize',{'protocolVersion':'2025-06-18','capabilities':{},'clientInfo':{'name':'bench','version':'1'}}); h={'mcp-session-id':sid} if sid else {}
r=rpc('tools/call',{'name':sys.argv[1],'arguments':json.loads(sys.argv[2])},h)[0].get('result') or {}
print('ERROR' if r.get('isError') else 'ok',''.join(c.get('text','') for c in r.get('content',[]))[:int(sys.argv[3]) if len(sys.argv)>3 else 1500])
