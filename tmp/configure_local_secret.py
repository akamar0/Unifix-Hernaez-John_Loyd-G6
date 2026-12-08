from pathlib import Path
import secrets
p = Path('.env')
text = p.read_text(encoding='utf-8') if p.exists() else ''
keys = {line.split('=', 1)[0].strip() for line in text.splitlines() if '=' in line and not line.lstrip().startswith('#')}
if 'DJANGO_SECRET_KEY' not in keys:
    with p.open('a', encoding='utf-8', newline='') as f:
        if text and not text.endswith(('\n', '\r')):
            f.write('\n')
        f.write('DJANGO_SECRET_KEY=' + secrets.token_urlsafe(64) + '\n')
print('DJANGO_SECRET_KEY configured:', p.exists() and any(line.startswith('DJANGO_SECRET_KEY=') for line in p.read_text(encoding='utf-8').splitlines()))
