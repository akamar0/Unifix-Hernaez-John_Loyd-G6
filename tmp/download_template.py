import ssl,urllib.request
url='https://docs.google.com/document/d/1Al7yj9VGDLxyLvzvPpHRiTsDNfu7dn_/export?format=docx'
ctx=ssl.create_default_context(cafile=r'C:\Program Files\Git\mingw64\etc\ssl\certs\ca-bundle.crt')
try:
 req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
 with urllib.request.urlopen(req,context=ctx,timeout=30) as r:
  data=r.read()
  open(r'tmp\PD3-Hardening-Report-Template.docx','wb').write(data)
  print('downloaded bytes',len(data),'content-type',r.headers.get('Content-Type'))
except Exception as e:
 print(type(e).__name__,str(e)[:300])
