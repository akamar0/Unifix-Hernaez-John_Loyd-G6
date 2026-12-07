from pathlib import Path
p=Path('tmp/build_pd3_report.py')
lines=p.read_text(encoding='utf-8-sig').splitlines()
def replace_one(prefix,new):
    global lines
    indices=[i for i,x in enumerate(lines) if x.startswith(prefix)]
    if len(indices)!=1: raise SystemExit(f'Expected one line starting {prefix!r}, got {len(indices)}')
    lines[indices[0]]=new

def replace_block(start_prefix,end_exact,new_lines):
    global lines
    starts=[i for i,x in enumerate(lines) if x.startswith(start_prefix)]
    if len(starts)!=1: raise SystemExit(f'Expected one block start {start_prefix!r}, got {len(starts)}')
    start=starts[0]
    ends=[i for i in range(start+1,len(lines)) if lines[i]==end_exact]
    if not ends: raise SystemExit(f'No block end {end_exact!r}')
    end=ends[0]
    lines=lines[:start]+new_lines+lines[end+1:]

replace_one("story += [mt, Spacer(1,0.28*inch)", "story += [mt, Spacer(1,0.28*inch), P('Purpose','Section'), P('This report records the hardening completed for UniFix\\'s existing support-ticket workflow and standard account features. No new product feature was added. Evidence comes from the repository and the PostgreSQL-backed Django test run.','BodyX'), P('The GitHub API verified this repository is public. Its canonical address is the one shown above; the configured remote was updated after GitHub redirected the original IM2 URL.','Callout'), PageBreak()]")
replace_one(" [P('ISS-01", " [P('ISS-01 - PostgreSQL workflow had not been verified.','SmallX'),P('Automated checks resolved; manual demo remains open.','SmallX'),P('The full Django suite passes on a dedicated PostgreSQL test database: 22 tests cover ticket creation, staff ownership, administrator resolution, assigned-technician updates, and standard accounts. A read-only query found neither historical demo username in the configured application database, and browser sign-in/screenshots remain unverified.','SmallX')],")
replace_one(" [P('ISS-02", " [P('ISS-02 - Verify the status of PR #4 on GitHub.','SmallX'),P('Resolved - live GitHub API confirms merged.','SmallX'),P('GitHub reports PR #4 closed and merged into develop on December 5, 2026. The merge commit is 4c8a16d. The repository is publicly accessible.','SmallX')],")
replace_one("story += [P('5. Branches and Pull Requests'", "story += [P('5. Branches and Pull Requests','Section'), P('Existing PD2 merges include PR #4 (merge commit 4c8a16d), PR #8 (5472433), and PR #9 from develop into main (86174bf). PD3 work uses three branches based on the updated develop branch; each PR below targets develop.','BodyX')]")
replace_block('pr_rows=[', ']', [
"pr_rows=[",
" [P('PD3 work item','SmallWhite'),P('Work branch','SmallWhite'),P('Pull request into develop','SmallWhite')],",
" [P('Custom 404/500 pages and PD2 ticket fixes','SmallX'),P('hardening/error-pages','SmallX'),P('<link href=\"https://github.com/akamar0/Unifix-Hernaez-John_Loyd-G6/pull/10\" color=\"#2878A8\">PR #10</link>','SmallX')],",
" [P('Ticket hardening regression suite (18 tests)','SmallX'),P('test/ticket-hardening','SmallX'),P('<link href=\"https://github.com/akamar0/Unifix-Hernaez-John_Loyd-G6/pull/11\" color=\"#2878A8\">PR #11</link>','SmallX')],",
" [P('PostgreSQL test isolation, README, and report','SmallX'),P('hardening/postgres-test-isolation','SmallX'),P('<link href=\"https://github.com/akamar0/Unifix-Hernaez-John_Loyd-G6/pull/12\" color=\"#2878A8\">PR #12</link>','SmallX')],",
"]"
])
replace_one("story += [table(pr_rows", "story += [table(pr_rows,[2.5*inch,2.25*inch,1.98*inch]), P('The three PD3 work branches and their PRs target develop. The release promotion follows through a PR from develop into main after integration.','Callout'), PageBreak()]")
replace_one(" [P('High','SmallX'),P('Confirm public repository identity.'", " [P('High','SmallX'),P('Submit the public repository link.','SmallX'),P('After the develop-to-main release merge, submit the confirmed repository URL through the PD3 Google Form.','SmallX')],")
replace_one(" [P('High','SmallX'),P('Promote develop into main.'", " [P('High','SmallX'),P('Promote develop into main.','SmallX'),P('After the three work PRs merge into develop, complete the required release pull request from develop into main.','SmallX')],")
replace_one(" [P('PD3-01'", " [P('PD3-01','SmallX'),P('The two historical demo usernames are absent from the configured application database.','SmallX'),P('Create or locate the correct test accounts and verify role assignments before submitting. The current PDF labels prior credentials as historical and unverified.','SmallX')],")
replace_one(" [P('PD3-02'", " [P('PD3-02','SmallX'),P('Manual browser testing and screenshots are pending.','SmallX'),P('The suite verifies the workflow on PostgreSQL, but this environment has no browser session for manual sign-in and UI evidence.','SmallX')],")
replace_one(" [P('PD3-03'", " [P('PD3-03','SmallX'),P('The linked Google Docs template returned 404.','SmallX'),P('The report includes each section named in the PD3 instructions; compare it with the source template if access becomes available.','SmallX')],")
replace_one("story += [table(outstanding", "story += [table(outstanding,[0.8*inch,2.35*inch,4.03*inch]), P('8. Test Accounts','Section'), P('The supplied PD2 report lists these test-only credentials. A read-only query of the configured application database found neither username. Their role fields and current validity are unverified; the password values are historical references only.','BodyX')]")
replace_block('account_rows=[', ']', [
"account_rows=[",
" [P('Role listed in PD2','SmallWhite'),P('Username','SmallWhite'),P('Historical test password','SmallWhite'),P('Current database result','SmallWhite')],",
" [P('Admin','SmallX'),P('Admin','SmallX'),P('Local101','SmallX'),P('Not found; role unverified','SmallX')],",
" [P('Staff','SmallX'),P('Staff.test','SmallX'),P('Local101','SmallX'),P('Not found; role unverified','SmallX')],",
" [P('IT Support Administrator','SmallX'),P('Not listed','SmallX'),P('Not provided','SmallX'),P('No account listed','SmallX')],",
" [P('IT Technician','SmallX'),P('Not listed','SmallX'),P('Not provided','SmallX'),P('No account listed','SmallX')],",
"]"
])
p.write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('updated report source')
