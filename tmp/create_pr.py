import base64, json, ssl, subprocess, urllib.error, urllib.request
repo = 'akamar0/Unifix-Hernaez-John_Loyd-G6'
proc = subprocess.run(['git','credential','fill'], input='protocol=https\nhost=github.com\n\n', text=True, capture_output=True, check=True)
creds = dict(line.split('=',1) for line in proc.stdout.splitlines() if '=' in line)
if not creds.get('username') or not creds.get('password'):
    raise SystemExit('GitHub credential helper returned no usable credential.')
auth = base64.b64encode((creds['username'] + ':' + creds['password']).encode()).decode()
data = {
  'title': 'Harden error handling and close PD2 ticket issues',
  'head': 'hardening/error-pages',
  'base': 'develop',
  'body': ('## Summary\n- Bring the current PD2 ticket workflow corrections into develop.\n- Add branded custom 404 and 500 pages.\n\n## Verification\n- The full local Django suite passed 22 tests against PostgreSQL; test coverage is added in the next work branch.\n- This pull request adds no new product features.')
}
req = urllib.request.Request('https://api.github.com/repos/' + repo + '/pulls', data=json.dumps(data).encode(), headers={
 'Authorization': 'Basic ' + auth, 'Accept': 'application/vnd.github+json', 'User-Agent': 'UniFix-PD3-Hardening',
 'X-GitHub-Api-Version': '2022-11-28', 'Content-Type': 'application/json'}, method='POST')
ctx = ssl.create_default_context(cafile=r'C:\Program Files\Git\mingw64\etc\ssl\certs\ca-bundle.crt')
try:
    with urllib.request.urlopen(req, timeout=30, context=ctx) as res:
        obj = json.loads(res.read())
        print(json.dumps({'number':obj.get('number'),'url':obj.get('html_url'),'state':obj.get('state'),'title':obj.get('title')}))
except urllib.error.HTTPError as e:
    print(json.dumps({'status':e.code,'message':e.read().decode('utf-8','replace')[:500]}))
