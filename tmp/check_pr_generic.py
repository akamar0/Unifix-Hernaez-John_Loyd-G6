import base64,json,ssl,subprocess,sys,urllib.request
number=sys.argv[1]
p=subprocess.run(['git','credential','fill'],input='protocol=https\nhost=github.com\n\n',text=True,capture_output=True,check=True)
c=dict(line.split('=',1) for line in p.stdout.splitlines() if '=' in line)
a=base64.b64encode((c['username']+':'+c['password']).encode()).decode()
req=urllib.request.Request(f'https://api.github.com/repos/akamar0/Unifix-Hernaez-John_Loyd-G6/pulls/{number}',headers={'Authorization':'Basic '+a,'Accept':'application/vnd.github+json','User-Agent':'UniFix-PD3-Hardening'})
ctx=ssl.create_default_context(cafile=r'C:\Program Files\Git\mingw64\etc\ssl\certs\ca-bundle.crt')
with urllib.request.urlopen(req,context=ctx,timeout=30) as r:
 o=json.loads(r.read());print(json.dumps({k:o.get(k) for k in ['number','state','draft','mergeable','mergeable_state','merged','title']}))
