import base64,json,ssl,subprocess,urllib.request
p=subprocess.run(['git','credential','fill'],input='protocol=https\nhost=github.com\n\n',text=True,capture_output=True,check=True)
c=dict(line.split('=',1) for line in p.stdout.splitlines() if '=' in line)
a=base64.b64encode((c['username']+':'+c['password']).encode()).decode()
headers={'Authorization':'Basic '+a,'Accept':'application/vnd.github+json','User-Agent':'UniFix-PD3-Hardening'}
ctx=ssl.create_default_context(cafile=r'C:\Program Files\Git\mingw64\etc\ssl\certs\ca-bundle.crt')
repo='https://api.github.com/repos/akamar0/Unifix-Hernaez-John_Loyd-G6'
with urllib.request.urlopen(urllib.request.Request(repo,headers=headers),context=ctx,timeout=30) as r:
 o=json.loads(r.read());print(json.dumps({'repo':o['full_name'],'private':o['private']}))
for n in [10,11,12,15,16]:
 with urllib.request.urlopen(urllib.request.Request(f'{repo}/pulls/{n}',headers=headers),context=ctx,timeout=30) as r:
  o=json.loads(r.read());print(json.dumps({'pr':n,'state':o['state'],'merged':o['merged'],'base':o['base']['ref'],'head':o['head']['ref']}))
