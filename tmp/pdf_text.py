import re, zlib
b = open(r'C:\Users\Lenovo\Downloads\Unifix_Hernaez_JohnLoyd_G6.pdf', 'rb').read()
streams = re.findall(rb'stream\r?\n(.*?)\r?\nendstream', b, re.S)
for idx, raw in enumerate(streams):
    try: d=zlib.decompress(raw)
    except Exception: continue
    chunks=[]
    for arr in re.findall(rb'\[(.*?)\]\s*TJ', d, re.S):
        vals=[]
        for q in re.findall(rb'\(((?:\\.|[^\\)])*)\)', arr, re.S):
            q=q.replace(rb'\\(',b'(').replace(rb'\\)',b')').replace(rb'\\\\',b'\\')
            vals.append(q.decode('latin1','replace'))
        s=''.join(vals).strip()
        if s: chunks.append(s)
    if chunks:
        print('\n--- stream',idx,'---')
        print('\n'.join(chunks))
