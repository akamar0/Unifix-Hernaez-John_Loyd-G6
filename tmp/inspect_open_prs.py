import base64,json,ssl,subprocess,urllib.request
p=subprocess.run(['git','credential','fill'],input='protocol=https\nhost=github.com\n\n',text=True,capture_output=True,check=True)
c=dict(line.split('=',1) for line in p.stdout.splitlines() if '=' in line)
a=base64.b64encode((c['username']+':'+c['password']).encode()).decode()
ctx=ssl.create_default_context(cafile=r'C:\Program Files\Git\mingw64\etc\ssl\certs\ca-bundle.crt')
for path in ['/pulls?state=open&per_page=100','/pulls/15']:
 req=urllib.request.Request('https://api.github.com/repos/akamar0/Unifix-Hernaez-John_Loyd-G6'+path,headers={'Authorization':'Basic '+a,'Accept':'application/vnd.github+json','User-Agent':'UniFix-PD3-Hardening'})
 with urllib.request.urlopen(req,context=ctx,timeout=30) as r:
  obj=json.loads(r.read())
  if isinstance(obj,list): print(json.dumps([{'number':x['number'],'title':x['title'],'head':x['head']['ref'],'base':x['base']['ref']} for x in obj]))
  else: print(json.dumps({k:obj.get(k) for k in ['number','state','mergeable','mergeable_state','title']}))
