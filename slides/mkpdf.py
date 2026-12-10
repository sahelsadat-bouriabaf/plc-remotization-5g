import json
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,Image,PageBreak,KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import glob
fs=glob.glob('/usr/share/fonts/**/LiberationSerif-Regular.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/LiberationSans-Regular.ttf',recursive=True)
def reg(name,pat):
    for suf,n in (('Regular',name),('Bold',name+'-Bold'),('Italic',name+'-Italic')):
        f=glob.glob(f'/usr/share/fonts/**/{pat}-{suf}.ttf',recursive=True)[0]; pdfmetrics.registerFont(TTFont(n,f))
reg('Sans','LiberationSans'); reg('Serif','LiberationSerif')
RED=colors.HexColor('#9E1B32'); GREY=colors.HexColor('#666666')
H1=ParagraphStyle('h1',fontName='Serif-Bold',fontSize=22,leading=27,spaceAfter=6)
H2=ParagraphStyle('h2',fontName='Serif-Bold',fontSize=14,leading=18,textColor=RED,spaceBefore=10,spaceAfter=4)
B=ParagraphStyle('b',fontName='Sans',fontSize=11,leading=16.5,spaceAfter=6)
SM=ParagraphStyle('sm',fontName='Sans',fontSize=9.5,leading=13,textColor=GREY)
SP=ParagraphStyle('sp',fontName='Serif',fontSize=12.5,leading=19)
BL=ParagraphStyle('bl',parent=B,leftIndent=14,bulletIndent=2)
d=json.load(open('script.json'))
tot=sum(s['sec'] for s in d)
def foot(c,doc):
    c.saveState();c.setFont('Sans',8.5);c.setFillColor(GREY)
    c.drawString(2*cm,1.2*cm,'Defence script · Sahelsadat Bouriabaf');c.drawRightString(A4[0]-2*cm,1.2*cm,str(doc.page));c.restoreState()
doc=SimpleDocTemplate('Defence_Script_Sahelsadat_Bouriabaf.pdf',pagesize=A4,leftMargin=2*cm,rightMargin=2*cm,topMargin=2*cm,bottomMargin=2*cm,title='Defence presentation script',author='Sahelsadat Bouriabaf')
E=[]
E.append(Paragraph('What to say in the defence presentation',H1))
E.append(Paragraph('Measurement-Based Remotization of PLC Tasks over an Emulated 5G Network · Sahelsadat Bouriabaf · Supervisor: Prof. Roberto Verdone',SM))
E.append(Spacer(1,10))
E.append(Paragraph('How to use this script',H2))
for t in [f'The text is written to be <b>spoken</b>, in short sentences, at a calm pace of about 115 words per minute. The whole talk takes about <b>{tot//60} minutes {tot%60:02d} seconds</b>. If your slot is longer, slow down and add a pause after each key number; if it is shorter, see the cuts below.',
 'Do not read the text word by word. Learn the first sentence of every slide and the key numbers; the rest follows from the slide.',
 'The same text is in the speaker notes of the PowerPoint file, so you can see it in presenter view.',
 'Say the numbers slowly and look at the committee when you say them: 27.5% to 3.3%, 4 of 10 runs, 3 to 6 of 25 tasks.']:
    E.append(Paragraph(t,BL,bulletText='•'))
E.append(Paragraph('If you are short of time',H2))
E.append(Paragraph('Skip slide 8 (experiments table) with one sentence, and shorten slide 3 (context) to two sentences. If you need to cut more, merge slides 9 and 10 into one: "the delay is large and heavy-tailed, so only 3 to 6 of 25 tasks qualify on 5G".',B))
rows=[[Paragraph('<b>Slide</b>',SM),Paragraph('<b>Title</b>',SM),Paragraph('<b>Time</b>',SM)]]+[[str(i+1),Paragraph(s['title'],SM),s['time']] for i,s in enumerate(d)]
t=Table(rows,colWidths=[1.5*cm,12*cm,2*cm]);t.setStyle(TableStyle([('FONT',(0,0),(-1,-1),'Sans',9.5),('LINEBELOW',(0,0),(-1,0),0.8,colors.black),('LINEBELOW',(0,1),(-1,-1),0.3,colors.HexColor('#CCCCCC')),('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2)]))
E.append(Spacer(1,6));E.append(Paragraph('Timing plan',H2));E.append(t)
E.append(PageBreak())
for i,s in enumerate(d):
    img=Image(f'th-{i+1:02d}.jpg',width=7.2*cm,height=7.2*cm*562.5/1000)
    head=Paragraph(f'Slide {i+1} · {s["title"]} <font color="#666666" size="10">({s["time"]})</font>',ParagraphStyle('sh',fontName='Serif-Bold',fontSize=13.5,leading=17,textColor=RED))
    body=Paragraph(s['text'],SP)
    blk=KeepTogether([head,Spacer(1,4),Table([[img,body]],colWidths=[7.6*cm,9.4*cm],style=TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(1,0),(1,0),0)])),Spacer(1,14)])
    E.append(blk)
E.append(PageBreak())
E.append(Paragraph('Questions the committee may ask, and short answers',H1))
QA=[('Why the 99th percentile and a 20% margin?','The tail of the delay decides whether a deadline is missed, so a high percentile is the right quantity. The margin of 20% covers the error of estimating p99 from 200 samples. Both are design choices and I did not tune them; a sensitivity study is future work.'),
('The delay is hundreds of milliseconds, but URLLC promises about 1 ms. Why?','Because the radio is emulated in software on a shared virtual machine, with a default configuration and no low-latency tuning. The numbers describe this testbed, not a commercial network. The method does not depend on the absolute values.'),
('Are the stalls real, or an artifact of the emulation?','I cannot exclude that part of them comes from the emulation, for example from a busy processor. But the qualitative result, that a one-time measurement does not describe a link with rare stalls, does not depend on the cause of the stalls.'),
('Why only two runs for the monitor?','One run takes six to seven minutes for five PLCs, mostly calibration. The effect is large and the two groups do not overlap, but I agree that the size of the effect is uncertain. More runs are the first thing I would add.'),
('Why did you choose those scale factors for the deadlines?','After the first measurements all tasks were local, because the deadlines were too short. I scaled them so that the deadlines span the measured delay. This means the number of remote tasks is partly set by me, and I state this in the thesis.'),
('Would the monitor work on a real PLC?','It needs a local version of each task. In the testbed both sides run the same code. On a real PLC the local CPU is limited, so the fallback might be a reduced version of the task, or holding the last output. The monitor would be the trigger of that fallback.'),
('Why does the monitor flap after the outage, and how do you fix it?','After a cut the link does not recover at once, and two good test requests (a hold time of six seconds) are not enough proof. A longer hold time, more test requests, or a back-off after repeated failures would help, at the cost of more local execution.'),
('What is new compared with related work?','Switching between an edge controller and a local fallback has been studied. What I add is the per-task classification of a PLC from a start-up measurement, a measurement of how often that classification fails when the link stalls, and an evaluation of a simple monitor under a controlled outage. My literature search was limited, not systematic.'),
('Does the number of PLCs matter?','In my data, no clear trend with two, three and five PLCs, because the stalls dominate. The calibration is done per PLC, so it cannot show a load effect. A test at fixed path loss would separate the two; I did not do it.'),
('What about safety?','The emergency stop is forced to local execution and never depends on the network. The remote tasks are the slow ones, such as supervision and counting.')]
for q,a in QA:
    E.append(KeepTogether([Paragraph(q,H2),Paragraph(a,B)]))
doc.build(E,onFirstPage=foot,onLaterPages=foot)
print('ok')
