from pathlib import Path
p=Path('tmp/build_pd3_report.py')
lines=p.read_text(encoding='utf-8-sig').splitlines()
def replace_one(prefix,new):
    global lines
    ix=[i for i,x in enumerate(lines) if x.startswith(prefix)]
    if len(ix)!=1: raise SystemExit(f'expected one {prefix!r}, got {len(ix)}')
    lines[ix[0]]=new
def replace_block(prefix,new):
    global lines
    ix=[i for i,x in enumerate(lines) if x.startswith(prefix)]
    if len(ix)!=1: raise SystemExit(f'expected one block {prefix!r}, got {len(ix)}')
    start=ix[0]
    end=next((i for i in range(start+1,len(lines)) if lines[i]==']'),None)
    if end is None: raise SystemExit('block end not found')
    lines=lines[:start]+new+lines[end+1:]
replace_block('pr_rows=[',[
"pr_rows=[",
" [P('PD3 work item','SmallWhite'),P('Work branch','SmallWhite'),P('Pull request into develop','SmallWhite')],",
" [P('Custom 404/500 pages and PD2 ticket fixes','SmallX'),P('hardening/error-pages','SmallX'),P('<link href=\"https://github.com/akamar0/Unifix-Hernaez-John_Loyd-G6/pull/10\" color=\"#2878A8\">PR #10 - merged</link>','SmallX')],",
" [P('Ticket hardening regression suite (18 tests)','SmallX'),P('test/ticket-hardening','SmallX'),P('<link href=\"https://github.com/akamar0/Unifix-Hernaez-John_Loyd-G6/pull/11\" color=\"#2878A8\">PR #11 - merged</link>','SmallX')],",
" [P('PostgreSQL test isolation and README','SmallX'),P('hardening/postgres-test-isolation','SmallX'),P('<link href=\"https://github.com/akamar0/Unifix-Hernaez-John_Loyd-G6/pull/12\" color=\"#2878A8\">PR #12 - merged</link>','SmallX')],",
"]"])
replace_one("story += [table(pr_rows", "story += [table(pr_rows,[2.5*inch,2.25*inch,1.98*inch]), P('PRs #10, #11, and #12 have merged into develop. The release promotion follows through a pull request from develop into main.','Callout'), PageBreak()]")
replace_block('remaining=[',[
"remaining=[",
" [P('Priority','SmallWhite'),P('Task','SmallWhite'),P('Details','SmallWhite')],",
" [P('High','SmallX'),P('Submit the public repository link.','SmallX'),P('After the develop-to-main release merge, submit the confirmed repository URL through the PD3 Google Form.','SmallX')],",
" [P('High','SmallX'),P('Verify demo accounts and run the UI flow.','SmallX'),P('The PD2 report lists Admin and Staff.test accounts, but neither username exists in the configured application database. Confirm current role-mapped credentials, test the flow in a browser, and capture screenshots.','SmallX')],",
" [P('Medium','SmallX'),P('Compare with the linked PD3 report template.','SmallX'),P('The Google Docs template returned 404. This report follows all sections enumerated in the submitted instructions; compare it with the original template when access is available.','SmallX')],",
"]"])
p.write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('report source finalized for merged PD3 PRs')
