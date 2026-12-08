from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfbase.pdfmetrics import stringWidth
from pathlib import Path

OUT = Path(r'C:\Users\Lenovo\IM2\docs\UniFix-Hernaez-JohnLoyd-G6-PD3.pdf')
OUT.parent.mkdir(parents=True, exist_ok=True)
NAVY = colors.HexColor('#173F67')
BLUE = colors.HexColor('#2878A8')
PALE = colors.HexColor('#EAF2F8')
PALE2 = colors.HexColor('#F5F8FB')
GRID = colors.HexColor('#CBD5DF')
TEXT = colors.HexColor('#243342')
MUTED = colors.HexColor('#5F6E7D')

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='CoverTitle', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=25, leading=30, textColor=NAVY, alignment=TA_CENTER, spaceAfter=8))
styles.add(ParagraphStyle(name='CoverSub', parent=styles['Normal'], fontName='Helvetica', fontSize=12, leading=17, textColor=MUTED, alignment=TA_CENTER, spaceAfter=16))
styles.add(ParagraphStyle(name='Section', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=15, leading=18, textColor=NAVY, spaceBefore=8, spaceAfter=7, keepWithNext=True))
styles.add(ParagraphStyle(name='Subsection', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=11, leading=14, textColor=BLUE, spaceBefore=7, spaceAfter=5, keepWithNext=True))
styles.add(ParagraphStyle(name='BodyX', parent=styles['BodyText'], fontName='Helvetica', fontSize=9, leading=12.3, textColor=TEXT, spaceAfter=5))
styles.add(ParagraphStyle(name='SmallX', parent=styles['BodyText'], fontName='Helvetica', fontSize=7.8, leading=10, textColor=TEXT, spaceAfter=0))
styles.add(ParagraphStyle(name='SmallWhite', parent=styles['BodyText'], fontName='Helvetica-Bold', fontSize=7.7, leading=9.5, textColor=colors.white, spaceAfter=0))
styles.add(ParagraphStyle(name='MetaLabel', parent=styles['BodyText'], fontName='Helvetica-Bold', fontSize=8.5, leading=11, textColor=NAVY, spaceAfter=0))
styles.add(ParagraphStyle(name='MetaValue', parent=styles['BodyText'], fontName='Helvetica', fontSize=8.5, leading=11, textColor=TEXT, spaceAfter=0))
styles.add(ParagraphStyle(name='Callout', parent=styles['BodyText'], fontName='Helvetica', fontSize=8.5, leading=11, textColor=TEXT, backColor=PALE, borderColor=GRID, borderWidth=0.5, borderPadding=7, spaceBefore=4, spaceAfter=8))

P = lambda text, style='BodyX': Paragraph(text, styles[style])

def table(data, widths, header=True):
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign='LEFT')
    commands = [
        ('GRID',(0,0),(-1,-1),0.45,GRID),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),
        ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),
        ('ROWBACKGROUNDS',(0,1 if header else 0),(-1,-1),[colors.white,PALE2]),
    ]
    if header:
        commands += [('BACKGROUND',(0,0),(-1,0),NAVY),('TEXTCOLOR',(0,0),(-1,0),colors.white)]
    t.setStyle(TableStyle(commands))
    return t

W = 7.18*inch
story=[]
story += [Spacer(1,0.6*inch), P('UNIFIX','CoverTitle'), P('PD3 HARDENING REPORT','CoverSub'), Spacer(1,4)]
meta = [
 [P('System','MetaLabel'),P('UniFix','MetaValue')],
 [P('Student','MetaLabel'),P('John Loyd D. Hernaez','MetaValue')],
 [P('Section','MetaLabel'),P('G6','MetaValue')],
 [P('Increment','MetaLabel'),P('Project Development 3 - Hardening','MetaValue')],
 [P('GitHub repository','MetaLabel'),P('<link href="https://github.com/akamar0/IM2" color="#2878A8">https://github.com/akamar0/IM2</link>','MetaValue')],
 [P('Report date','MetaLabel'),P('December 7, 2026','MetaValue')],
]
mt=Table(meta,colWidths=[1.5*inch,5.45*inch],hAlign='CENTER')
mt.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.45,GRID),('BACKGROUND',(0,0),(0,-1),PALE),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
story += [mt, Spacer(1,0.28*inch), P('Purpose','Section'), P('This report records the hardening completed for UniFix\'s existing support-ticket workflow and standard account features. No new product feature was added. Evidence comes from the repository and the PostgreSQL-backed Django test run.','BodyX'), P('The GitHub API verified this repository is public. Its canonical address is the one shown above; the configured remote was updated after GitHub redirected the original IM2 URL.','Callout'), PageBreak()]

story += [P('1. Project Overview','Section'), P('UniFix is a university IT support portal for Cebu Institute of Technology - University. University Personnel submit IT issue tickets, follow status and support updates, and edit or delete tickets while they remain pending. IT Support Administrators review tickets, update status, and send a resolution report. Technicians can view and update tickets assigned to them. System Administrators oversee the queue and manage accounts through Django Admin.','BodyX'), P('The PD3 objective was to make the existing core workflow and account features handle invalid input, unauthorized access, and unexpected requests safely. Equipment borrowing, inventory, maintenance history, notifications, and analytics remain future work.','BodyX')]
story += [P('2. PD2 Outstanding Issues','Section')]
issue_rows=[
 [P('Issue','SmallWhite'),P('Status','SmallWhite'),P('PD3 evidence and disposition','SmallWhite')],
 [P('ISS-01 - PostgreSQL workflow had not been verified.','SmallX'),P('Automated checks resolved; manual demo remains open.','SmallX'),P('The full Django suite passes on a dedicated PostgreSQL test database: 22 tests cover ticket creation, staff ownership, administrator resolution, assigned-technician updates, and standard accounts. A read-only query found neither historical demo username in the configured application database, and browser sign-in/screenshots remain unverified.','SmallX')],
 [P('ISS-02 - Verify the status of PR #4 on GitHub.','SmallX'),P('Resolved - live GitHub API confirms merged.','SmallX'),P('GitHub reports PR #4 closed and merged into develop on December 5, 2026. The merge commit is 4c8a16d. The repository is publicly accessible.','SmallX')],
]
story += [table(issue_rows,[1.7*inch,1.4*inch,4.08*inch]), Spacer(1,8), P('3. Hardening Checklist and Evidence','Section')]
check_rows=[
 [P('Area','SmallWhite'),P('Result','SmallWhite'),P('Evidence in the implementation','SmallWhite')],
 [P('Server-side validation','SmallX'),P('Implemented and tested','SmallX'),P('TicketCreateForm trims text and enforces minimum lengths and a 5 MB image limit. Django ImageField validates image content. Admin and technician forms validate status, required reports, resolution notes, and allowed status transitions.','SmallX')],
 [P('Error pages and invalid IDs','SmallX'),P('Implemented and tested','SmallX'),P('Project URL handlers render custom 404 and 500 templates. Ticket access uses get_object_or_404 on role-scoped querysets. Tests cover invalid URLs, invalid IDs, and the custom handlers.','SmallX')],
 [P('Login, roles, and record ownership','SmallX'),P('Implemented and tested','SmallX'),P('Ticket views require login. The view layer checks personnel, IT administrator, and technician roles. Personnel and technicians receive only their own or assigned tickets; tests confirm a different user cannot read or edit a ticket by changing its ID.','SmallX')],
 [P('CSRF and request methods','SmallX'),P('Implemented and tested','SmallX'),P('POST forms include CSRF tokens. Deletion is POST-only and prompts for confirmation in the ticket detail page. Tests confirm missing CSRF tokens and GET deletion do not mutate records. Update views save changes only on POST.','SmallX')],
 [P('Database integrity','SmallX'),P('Implemented','SmallX'),P('Ticket numbers and user emails are unique. Model choices and validators constrain status, priority, message length, and ticket descriptions. Reporter and update-author links use PROTECT; ticket assignment uses SET_NULL; ticket updates cascade with ticket deletion.','SmallX')],
 [P('Transactions and repeat submissions','SmallX'),P('Implemented and tested','SmallX'),P('Administrator status/report changes and technician work updates run inside transaction.atomic(). Successful create, update, and delete actions redirect after POST.','SmallX')],
 [P('Database query scope','SmallX'),P('Implemented','SmallX'),P('Ticket lists select_related reporter and assignee; ticket detail update history selects_related author. Reporter and assignee filters are applied before fetching records.','SmallX')],
 [P('Standard account features','SmallX'),P('Covered by tests','SmallX'),P('Registration creates University Personnel accounts, hashes passwords, and does not accept a public role choice. Login/logout, role dashboards, and self-service profile routes are implemented; account tests cover registration, authentication redirects, role denial, and profile access.','SmallX')],
 [P('Secrets and debug setting','SmallX'),P('Hardened','SmallX'),P('DJANGO_SECRET_KEY is required from the environment or .env; DEBUG is controlled by DJANGO_DEBUG and defaults to False. .env remains listed in .gitignore and was not staged.','SmallX')],
]
story += [table(check_rows,[1.38*inch,1.15*inch,4.65*inch]), PageBreak()]

story += [P('4. Automated Test Results','Section'), P('Command: <font name="Courier">python manage.py test</font>','BodyX'), P('Result: 22 tests passed; 0 failures; Django system check reported no issues. The run used the configured PostgreSQL backend and a dedicated test database named test_unifix_pd3.','BodyX')]
result_rows=[
 [P('Coverage area','SmallWhite'),P('Evidence','SmallWhite'),P('Result','SmallWhite')],
 [P('Account features','SmallX'),P('Registration and password hashing; login-required profile; dashboard role denial; profile route.','SmallX'),P('4 passed','SmallX')],
 [P('Ticket input and lifecycle','SmallX'),P('Valid and invalid create; pending reporter delete; administrator status/report resolution; resolution report required.','SmallX'),P('Passed','SmallX')],
 [P('Access and HTTP controls','SmallX'),P('Login required; role checks; cross-user detail/edit blocked; GET delete rejected; missing CSRF rejected; invalid ID and attachment access return 404.','SmallX'),P('Passed','SmallX')],
 [P('Technician workflow','SmallX'),P('Assigned technician can post work update; another technician is blocked; backward status transition is rejected.','SmallX'),P('Passed','SmallX')],
 [P('Error handling','SmallX'),P('Custom 404 response and generic custom 500 handler.','SmallX'),P('Passed','SmallX')],
]
story += [table(result_rows,[1.4*inch,4.65*inch,1.13*inch]), Spacer(1,8), P('Test database note','Subsection'), P('The configured PostgreSQL service held an active session after the test suite closed its connection, so Django could not drop its temporary database during teardown. The project test runner now retains the isolated test database. This avoids deleting or reusing the development database; subsequent runs reuse the named test database.','BodyX')]
story += [P('5. Branches and Pull Requests','Section'), P('Existing PD2 merges include PR #4 (merge commit 4c8a16d), PR #8 (5472433), and PR #9 from develop into main (86174bf). PD3 work uses three branches based on the updated develop branch; each PR below targets develop.','BodyX')]
pr_rows=[
 [P('PD3 work item','SmallWhite'),P('Work branch','SmallWhite'),P('Pull request into develop','SmallWhite')],
 [P('Custom 404/500 pages and PD2 ticket fixes','SmallX'),P('hardening/error-pages','SmallX'),P('<link href="https://github.com/akamar0/Unifix-Hernaez-John_Loyd-G6/pull/10" color="#2878A8">PR #10 - merged</link>','SmallX')],
 [P('Ticket hardening regression suite (18 tests)','SmallX'),P('test/ticket-hardening','SmallX'),P('<link href="https://github.com/akamar0/Unifix-Hernaez-John_Loyd-G6/pull/11" color="#2878A8">PR #11 - merged</link>','SmallX')],
 [P('PostgreSQL test isolation and README','SmallX'),P('hardening/postgres-test-isolation','SmallX'),P('<link href="https://github.com/akamar0/Unifix-Hernaez-John_Loyd-G6/pull/12" color="#2878A8">PR #12 - merged</link>','SmallX')],
]
story += [table(pr_rows,[2.5*inch,2.25*inch,1.98*inch]), P('PRs #10, #11, and #12 have merged into develop. The release promotion follows through a pull request from develop into main.','Callout'), PageBreak()]

story += [P('6. Remaining Tasks','Section')]
remaining=[
 [P('Priority','SmallWhite'),P('Task','SmallWhite'),P('Details','SmallWhite')],
 [P('High','SmallX'),P('Submit the public repository link.','SmallX'),P('After the develop-to-main release merge, submit the confirmed repository URL through the PD3 Google Form.','SmallX')],
 [P('High','SmallX'),P('Verify demo accounts and run the UI flow.','SmallX'),P('The PD2 report lists Admin and Staff.test accounts, but neither username exists in the configured application database. Confirm current role-mapped credentials, test the flow in a browser, and capture screenshots.','SmallX')],
 [P('Medium','SmallX'),P('Compare with the linked PD3 report template.','SmallX'),P('The Google Docs template returned 404. This report follows all sections enumerated in the submitted instructions; compare it with the original template when access is available.','SmallX')],
]
story += [table(remaining,[0.8*inch,1.7*inch,4.68*inch]), P('7. Outstanding Issues','Section')]
outstanding=[
 [P('ID','SmallWhite'),P('Issue','SmallWhite'),P('Impact / next action','SmallWhite')],
 [P('PD3-01','SmallX'),P('The two historical demo usernames are absent from the configured application database.','SmallX'),P('Create or locate the correct test accounts and verify role assignments before submitting. The current PDF labels prior credentials as historical and unverified.','SmallX')],
 [P('PD3-02','SmallX'),P('Manual browser testing and screenshots are pending.','SmallX'),P('The suite verifies the workflow on PostgreSQL, but this environment has no browser session for manual sign-in and UI evidence.','SmallX')],
 [P('PD3-03','SmallX'),P('The linked Google Docs template returned 404.','SmallX'),P('The report includes each section named in the PD3 instructions; compare it with the source template if access becomes available.','SmallX')],
]
story += [table(outstanding,[0.8*inch,2.35*inch,4.03*inch]), P('8. Test Accounts','Section'), P('The supplied PD2 report lists these test-only credentials. A read-only query of the configured application database found neither username. Their role fields and current validity are unverified; the password values are historical references only.','BodyX')]
account_rows=[
 [P('Role listed in PD2','SmallWhite'),P('Username','SmallWhite'),P('Historical test password','SmallWhite'),P('Current database result','SmallWhite')],
 [P('Admin','SmallX'),P('Admin','SmallX'),P('Local101','SmallX'),P('Not found; role unverified','SmallX')],
 [P('Staff','SmallX'),P('Staff.test','SmallX'),P('Local101','SmallX'),P('Not found; role unverified','SmallX')],
 [P('IT Support Administrator','SmallX'),P('Not listed','SmallX'),P('Not provided','SmallX'),P('No account listed','SmallX')],
 [P('IT Technician','SmallX'),P('Not listed','SmallX'),P('Not provided','SmallX'),P('No account listed','SmallX')],
]
story += [table(account_rows,[1.3*inch,1.65*inch,1.5*inch,2.73*inch]), P('9. Declaration','Section'), P('This report was prepared from the current repository state, the test run completed on December 7, 2026, and the PD2 report supplied for this increment. The student should review the remaining items and confirm the account details before submission.','BodyX'), P('Student: John Loyd D. Hernaez    Section: G6    Date: December 7, 2026','BodyX')]

def page_footer(canvas, doc):
    canvas.saveState()
    w,h=letter
    canvas.setStrokeColor(GRID)
    canvas.setLineWidth(0.5)
    canvas.line(doc.leftMargin, 0.48*inch, w-doc.rightMargin, 0.48*inch)
    canvas.setFont('Helvetica',7.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(doc.leftMargin,0.31*inch,'UniFix | PD3 Hardening Report')
    canvas.drawRightString(w-doc.rightMargin,0.31*inch,f'Page {doc.page}')
    canvas.restoreState()

doc=SimpleDocTemplate(str(OUT),pagesize=letter,rightMargin=0.66*inch,leftMargin=0.66*inch,topMargin=0.62*inch,bottomMargin=0.68*inch,title='UniFix PD3 Hardening Report',author='John Loyd D. Hernaez',subject='PD3 hardening evidence and test report')
doc.build(story,onFirstPage=page_footer,onLaterPages=page_footer)
print(str(OUT), OUT.stat().st_size)
