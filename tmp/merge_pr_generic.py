import base64,json,ssl,subprocess,sys,urllib.request,urllib.error
n=sys.argv[1]
p=subprocess.run(['git','credential','fill'],input='protocol=https\nhost=github.com\n\n',text=True,capture_output=True,check=True)
c=dict(line.split('=',1) for line in p.stdout.splitlines() if '=' in line)
a=base64.b64encode((c['username']+':'+c['password']).encode()).decode()
data=json.dumps({'merge_method':'merge','commit_title':f'Merge PR #{n}: support-ticket hardening tests'}).encode()
req=urllib.request.Request(f'https://api.github.com/repos/akamar0/Unifix-Hernaez-John_Loyd-G6/pulls/{n}/merge',data=data,headers={'Authorization':'Basic '+a,'Accept':'application/vnd.github+json','User-Agent':'UniFix-PD3-Hardening','Content-Type':'application/json'},method='PUT')
ctx=ssl.create_default_context(cafile=r'C:\Program Files\Git\mingw64\etc\ssl\certs\ca-bundle.crt')
try:
 with urllib.request.urlopen(req,context=ctx,timeout=30) as r: print(json.dumps(json.loads(r.read())))
except urllib.error.HTTPError as e: print(json.dumps({'status':e.code,'message':e.read().decode('utf-8','replace')[:500]}))
