import ssl,urllib.request
url='https://forms.gle/gWaTzyixjsApoS2LA'
ctx=ssl.create_default_context(cafile=r'C:\Program Files\Git\mingw64\etc\ssl\certs\ca-bundle.crt')
try:
 req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
 with urllib.request.urlopen(req,context=ctx,timeout=30) as r:
  body=r.read()
  print('status',r.status,'final_url',r.geturl(),'bytes',len(body),'type',r.headers.get('Content-Type'))
  open(r'tmp\pd3_google_form.html','wb').write(body)
except Exception as e: print(type(e).__name__,str(e)[:250])
