from pathlib import Path
p=Path('tmp/update_report_source.py')
lines=p.read_text(encoding='utf-8-sig').splitlines()
new=[]
for line in lines:
    if line.startswith("replace_one(\" [P('High','SmallX'),P('Confirm public repository identity.'"):
        continue
    if line.startswith("replace_one(\" [P('High','SmallX'),P('Verify demo accounts and run the UI flow.'"):
        continue
    if line.startswith("replace_one(\" [P('High','SmallX'),P('Complete the PD3 Git workflow.'"):
        line="replace_one(\" [P('High','SmallX'),P('Complete the PD3 Git workflow.'\", \" [P('High','SmallX'),P('Promote develop into main.','SmallX'),P('After the three work PRs merge into develop, complete the required release pull request from develop into main.','SmallX')],\")"
    new.append(line)
p.write_text('\n'.join(new)+'\n',encoding='utf-8')
