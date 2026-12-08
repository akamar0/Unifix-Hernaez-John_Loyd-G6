import base64,json,ssl,subprocess,urllib.request
p=subprocess.run(['git','credential','fill'],input='protocol=https\nhost=github.com\n\n',text=True,capture_output=True,check=True)
c=dict(line.split('=',1) for line in p.stdout.splitlines() if '=' in line)
a=base64.b64encode((c['username']+':'+c['password']).encode()).decode()
headers={'Authorization':'Basic '+a,'Accept':'application/vnd.github+json','User-Agent':'UniFix-PD3-Hardening'}
ctx=ssl.create_default_context(cafile=r'C:\Program Files\Git\mingw64\etc\ssl\certs\ca-bundle.crt')
for url in ['https://api.github.com/repos/akamar0/Unifix-Hernaez-John_Loyd-G6','https://api.github.com/repos/akamar0/Unifix-Hernaez-John_Loyd-G6/pulls/4']:
 req=urllib.request.Request(url,headers=headers)
 with urllib.request.urlopen(req,context=ctx,timeout=30) as r:
  o=json.loads(r.read())
  if 'pulls/4' in url: print(json.dumps({'pull4_state':o.get('state'),'pull4_merged':o.get('merged'),'merged_at':o.get('merged_at'),'url':o.get('html_url')}))
  else: print(json.dumps({'repo':o.get('full_name'),'private':o.get('private'),'html_url':o.get('html_url')}))
