"""Generate a public English CV from website data; excludes private source-CV details."""
import json
from html import escape
from pathlib import Path
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

base=Path(__file__).parent
d=json.loads((base/'data/content.json').read_text(encoding='utf-8'))
for name, filename in [('Arial','arial.ttf'),('Arial-Bold','arialbd.ttf'),('Arial-Italic','ariali.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(Path('C:/Windows/Fonts')/filename)))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='Arial-Bold',italic='Arial-Italic',boldItalic='Arial-Bold')
s=getSampleStyleSheet()
s.add(ParagraphStyle(name='CVTitle',fontName='Arial-Bold',fontSize=25,leading=30,textColor=colors.HexColor('#183d32'),spaceAfter=10))
s.add(ParagraphStyle(name='CVBody',fontName='Arial',fontSize=9,leading=13,spaceAfter=7))
s.add(ParagraphStyle(name='CVSection',fontName='Arial-Bold',fontSize=14,leading=18,textColor=colors.HexColor('#183d32'),spaceBefore=17,spaceAfter=10,keepWithNext=True))
s.add(ParagraphStyle(name='CVSmall',fontName='Arial',fontSize=8,leading=11,textColor=colors.HexColor('#52645a'),spaceAfter=6))
story=[]
def clean(t):
    return str(t).replace('–','-').replace('—','-').replace('‘',"'").replace('’',"'").replace('“','"').replace('”','"')
def p(text,style='CVBody'):
    story.append(Paragraph(escape(clean(text)),s[style]))
def heading(text): p(text,'CVSection')
p('MINWOO BAEK, Ph.D.','CVTitle')
p(d['profile']['position']['en'])
p(d['profile']['affiliation']['en'])
p(d['profile']['email']+' | https://k-fruits.github.io/','CVSmall')
p('PUBLIC ACADEMIC CV | Updated '+d['settings']['updated'],'CVSmall')
p(d['profile']['intro']['en'])
heading('Education')
for x in d['profile']['education']:
    p(x['period'].split(' / ')[0]+' | '+x['title']['en']);p(x['description']['en'],'CVSmall')
heading('Professional Experience & International Training')
for x in d['profile']['experience']:
    p(x['period'].split(' / ')[0]+' | '+x['title']['en']);p(x['description']['en'],'CVSmall')
heading('Research Areas')
for x in d['research']:p(x['title']['en']+': '+x['summary']['en'])
heading('Publications')
p('Listed in the researcher-provided CV. Selected entries were cross-checked with publisher records. Journal indexing and unconfirmed joint-author roles are not asserted.','CVSmall')
for i,x in enumerate(sorted(d['publications'],key=lambda x:-x['year']),1):
    citation=f"{i}. {x['authors']} ({x['year']}). {x['title']}. {x['journal']}"
    if x['volume']: citation+=', '+x['volume']
    if x['issue']: citation+='('+x['issue']+')'
    if x['pages']: citation+=', '+x['pages']
    citation+='.'
    p(citation)
    p('https://doi.org/'+x['doi'],'CVSmall')
heading('Research Projects')
for x in d['projects']:
    p(x['period']+' | '+x['title']['en']);p('Role: '+x['role']['en']+'. Support: '+x['funder']['en'],'CVSmall')
heading('Awards')
for x in d['awards']:p(x['date']+' | '+x['title']['en'])
heading('Patents and Applications')
for x in d['patents']:
    p(x['title']['en'])
    label='Korea | Application '+x['applicationNumber']
    if x['registrationNumber']: label+=' | Registration '+x['registrationNumber']
    p(label,'CVSmall')
    if x.get('recordNote'): p(x['recordNote']['en'],'CVSmall')
    if x['url']: p(x['url'],'CVSmall')
heading('Academic Activities, Training & Scholarships')
for x in sorted(d['activities'],key=lambda x:x['date'],reverse=True):
    p(x['date']+' | '+x['title']['en']);p(x['description']['en'],'CVSmall')

def footer(canvas,doc):
    canvas.saveState();canvas.setStrokeColor(colors.HexColor('#d9dfd4'));canvas.line(44,40,551,40)
    canvas.setFont('Arial',8);canvas.setFillColor(colors.HexColor('#52645a'))
    canvas.drawString(44,26,'Minwoo Baek | Public academic CV | '+d['settings']['updated'])
    canvas.drawRightString(551,26,str(doc.page));canvas.restoreState()
out=base/'assets/cv-minwoo-baek.pdf'
SimpleDocTemplate(str(out),pagesize=(595.28,841.89),rightMargin=44,leftMargin=44,topMargin=40,bottomMargin=54,title='Minwoo Baek - Public Academic CV',author='Minwoo Baek').build(story,onFirstPage=footer,onLaterPages=footer)
print(out)
