import base64,json,ssl,subprocess,sys,urllib.error,urllib.request
repo='akamar0/Unifix-Hernaez-John_Loyd-G6'
head,title,body=sys.argv[1:4]
p=subprocess.run(['git','credential','fill'],input='protocol=https\nhost=github.com\n\n',text=True,capture_output=True,check=True)
c=dict(line.split('=',1) for line in p.stdout.splitlines() if '=' in line)
a=base64.b64encode((c['username']+':'+c['password']).encode()).decode()
data=json.dumps({'title':title,'head':head,'base':'develop','body':body}).encode()
req=urllib.request.Request('https://api.github.com/repos/'+repo+'/pulls',data=data,headers={'Authorization':'Basic '+a,'Accept':'application/vnd.github+json','User-Agent':'UniFix-PD3-Hardening','X-GitHub-Api-Version':'2022-11-28','Content-Type':'application/json'},method='POST')
ctx=ssl.create_default_context(cafile=r'C:\Program Files\Git\mingw64\etc\ssl\certs\ca-bundle.crt')
try:
 with urllib.request.urlopen(req,timeout=30,context=ctx) as r:
  o=json.loads(r.read());print(json.dumps({k:o.get(k) for k in ['number','html_url','state','title']}))
except urllib.error.HTTPError as e: print(json.dumps({'status':e.code,'message':e.read().decode('utf-8','replace')[:500]}))
