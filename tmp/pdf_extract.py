import re, zlib
path = r'C:\Users\Lenovo\Downloads\Unifix_Hernaez_JohnLoyd_G6.pdf'
b = open(path, 'rb').read()
print('bytes', len(b), 'pages', b.count(b'/Type /Page'))
streams = re.findall(rb'stream\r?\n(.*?)\r?\nendstream', b, re.S)
print('streams', len(streams))
for i, s in enumerate(streams):
    try:
        d = zlib.decompress(s)
    except Exception:
        continue
    if any(x in d for x in (b'BT', b'Tj', b'TJ')):
        print('---', i, '---')
        print(d.decode('latin1', 'replace')[:5000])
