from pathlib import Path
p=Path('tmp/update_report_source.py')
s=p.read_text(encoding='utf-8-sig')
marker="replace_one(\" [P('High','SmallX'),P('Complete the PD3 Git workflow.'"
insert="replace_one(\" [P('High','SmallX'),P('Confirm public repository identity.'\", \" [P('High','SmallX'),P('Submit the public repository link.','SmallX'),P('After the develop-to-main release merge, submit the confirmed repository URL through the PD3 Google Form.','SmallX')],\")\n"
if marker not in s: raise SystemExit('insert marker missing')
s=s.replace(marker,insert+marker,1)
p.write_text(s,encoding='utf-8')
