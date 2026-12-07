from pathlib import Path
p=Path('tmp/update_report_source.py')
lines=p.read_text(encoding='utf-8-sig').splitlines()
lines=[line for line in lines if not line.startswith("replace_one(\" [P('Medium','SmallX'),P('Use the linked PD3 report template.'")]
p.write_text('\n'.join(lines)+'\n',encoding='utf-8')
