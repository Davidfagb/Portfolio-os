from pathlib import Path
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
font_dir = Path('/usr/share/fonts/truetype/dejavu')
if (font_dir / 'DejaVuSans.ttf').exists():
    pdfmetrics.registerFont(TTFont('DFSans', str(font_dir / 'DejaVuSans.ttf')))
    pdfmetrics.registerFont(TTFont('DFSansBold', str(font_dir / 'DejaVuSans-Bold.ttf')))
else:
    from reportlab.pdfbase.pdfmetrics import Font
    pdfmetrics.registerFont(Font('DFSans', 'Helvetica', 'WinAnsiEncoding'))
    pdfmetrics.registerFont(Font('DFSansBold', 'Helvetica-Bold', 'WinAnsiEncoding'))
from reportlab.lib.pagesizes import A4
out=Path(__file__).resolve().parents[1] / 'public' / 'david-fagbuyiro-resume.pdf'
out.parent.mkdir(parents=True, exist_ok=True)
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='NameDF',fontName='DFSansBold',fontSize=25,leading=29,textColor=HexColor('#283e36'),spaceAfter=10))
styles.add(ParagraphStyle(name='HeadingDF',fontName='DFSansBold',fontSize=11,leading=15,textColor=HexColor('#4f6b53'),spaceBefore=17,spaceAfter=8))
styles.add(ParagraphStyle(name='RoleDF',fontName='DFSansBold',fontSize=10,leading=14,spaceAfter=3))
styles.add(ParagraphStyle(name='BodyDF',fontName='DFSans',fontSize=9,leading=14,textColor=HexColor('#46514c'),spaceAfter=6))
styles.add(ParagraphStyle(name='MetaDF',fontName='DFSans',fontSize=8,leading=12,textColor=HexColor('#808b81'),spaceAfter=4))
story=[]
def p(t,s='BodyDF'):return Paragraph(t,styles[s])
def add(t,s='BodyDF'):story.append(p(t,s))
def role(company,title,dates,desc):
 parts=[p(company+' | '+title,'RoleDF')]
 if dates:parts.append(p(dates,'MetaDF'))
 parts.append(p(desc));parts.append(Spacer(1,7));story.append(KeepTogether(parts))
add('DAVID FAGBUYIRO','NameDF')
add('Technical Writer &amp; Content Editor | AI Quality Analyst | Software Engineer','RoleDF')
add('<link href="mailto:dayveedo219@gmail.com">dayveedo219@gmail.com</link> | Fully remote opportunities','MetaDF')
add('<link href="https://www.linkedin.com/in/davidfagb">linkedin.com/in/davidfagb</link> | <link href="https://medium.com/@davidfagb">medium.com/@davidfagb</link>','MetaDF')
add('PROFILE','HeadingDF')
add('Technical writer and content editor with 5+ years of experience explaining software products and developer workflows. Background in software engineering, Computer Science, and AI quality analysis. Published work spans APIs, AI/ML, web development, messaging, and data extraction.')
add('SELECTED EXPERIENCE','HeadingDF')
role('Turing','AI Quality Analyst','','AI quality analysis and evaluation.')
role('Stream','Freelance Writer','','Developer-focused technical writing, including a published guide to group chat moderation using React Native, Stream Chat, and AI moderation.')
role('Twilio','Freelance Technical Writer','July 2024 - present','Practical tutorials using Go and Twilio to build SMS notification systems and messaging applications.')
role('OpenReplay','Freelance Technical Writer','October 2023 - present','Articles covering JavaScript, Vue, CSS, HTML, Turbopack, and frontend developer workflows.')
role('CodiumAI','Technical Writer & Editor','October 2022 - present','Writing, proofreading, and editing content about PR-Agent, Codiumate, and Cover-Agent.')
role('Strapi','Technical Writer','August 2020 - present','Articles and tutorials explaining headless CMS workflows and frontend integrations.')
add('CORE SKILLS','HeadingDF')
add('Technical writing | Content editing | Proofreading | Research | AI quality analysis | Go | Python | JavaScript | APIs | Web development')
story.append(PageBreak())
add('DAVID FAGBUYIRO','NameDF')
add('Writing, education &amp; additional experience','MetaDF')
add('SELECTED PUBLISHED WORK','HeadingDF')
for title,publisher,url in [
('How to Build a Group Chat with Moderation Using React Native','Stream','https://getstream.io/blog/group-chat-moderator/'),
('How to Scrape TCGplayer: Prices, Data, and the Rules','ScrapingBee','https://www.scrapingbee.com/blog/how-to-scrape-tcgplayer/'),
('Guide to Data Fetching in Next.js 14','Medium','https://medium.com/@davidfagb/guide-to-data-fetching-in-next-js-14-997518eff0f4'),
('Guide To Transfer Learning in Deep Learning','Medium','https://medium.com/@davidfagb/guide-to-transfer-learning-in-deep-learning-1f685db1fc94'),
('Implementing an SMS Auto-Responder with Twilio and Go','Twilio','https://www.twilio.com/en-us/blog/developers/community/implementing-an-sms-auto-responder-with-twilio-and-go')]:
 story.append(KeepTogether([p('<link href="'+url+'">'+title+'</link>','RoleDF'),p(publisher,'MetaDF'),Spacer(1,5)]))
add('ADDITIONAL EXPERIENCE','HeadingDF')
role('Cloudzilla','Ghost Technical Writer & Editor','October 2022 - present','Writing, proofreading, and editing content about software products and use cases.')
role('ContentLab','Ghost Technical Writer','October 2022 - 2023','Technical articles on web development, Java, and Python.')
role('The Inventors','Volunteer Content Editor','October 2021 - present','Proofreading and editing developer tutorials and programming articles.')
role('Instapop NG','Staff Content Editor','October 2021 - 2024','Editing content about frontend development, APIs, Java, and Python.')
add('EDUCATION','HeadingDF')
add('B.Tech, Computer Science | OAUSTECH | 2018 - 2023','RoleDF')
add('Software Development Master diploma | GIIT Africa | 2022','BodyDF')
add('PROJECTS & COMMUNITY','HeadingDF')
add('Projects include ApexChart, ApexFit, FolioCraft, Fitness Alarm, GradPilot, and Python/OpenCV experiments. Community involvement includes GDSC OAUSTECH, the Inventors Community, and volunteering at Open Source Africa 2023.')
def footer(c,d):
 c.setStrokeColor(HexColor('#dbe2d7'));c.line(45,38,A4[0]-45,38)
 c.setFont('DFSans',7);c.setFillColor(HexColor('#85907f'));c.drawString(45,26,'DAVID FAGBUYIRO | TECHNICAL WRITING & AI QUALITY');c.drawRightString(A4[0]-45,26,str(d.page))
SimpleDocTemplate(str(out),pagesize=A4,rightMargin=45,leftMargin=45,topMargin=42,bottomMargin=50,title='David Fagbuyiro - Resume',author='David Fagbuyiro').build(story,onFirstPage=footer,onLaterPages=footer)
print(out)
