from pathlib import Path
p=Path('tmp/update_report_source.py')
s=p.read_text(encoding='utf-8-sig')
s=s.replace("replace_one(\" [P('High','SmallX'),P('Complete the PD3 Git workflow.'", "replace_one(\" [P('High','SmallX'),P('Promote develop into main.'")
p.write_text(s,encoding='utf-8')
