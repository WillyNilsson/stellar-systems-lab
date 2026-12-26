"""Rebuild the three drafts from the Markdown tables and text.
Run in this directory with Python 3 and ReportLab 5.2.0. No network is used.
The original PDFs were set in Georgia and Arial on macOS. Set PAPER_FONTS
to a folder with the equivalent four TTFs on another operating system.
"""
from pathlib import Path
import math, os, re, html
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
ROOT=Path(__file__).resolve().parent
D=Path(os.environ.get('PAPER_FONTS','/System/Library/Fonts/Supplemental'))
for key,file in [('Text','Georgia'),('Heavy','Georgia Bold'),('Sans','Arial'),('Strong','Arial Bold')]:
    fm.registerFont(TTFont(key,str(D/(file+'.ttf'))))
fm.registerFontFamily('Text',normal='Text',bold='Heavy',italic='Text',boldItalic='Heavy')
fm.registerFontFamily('Sans',normal='Sans',bold='Strong',italic='Sans',boldItalic='Strong')
W,H=A4
L=58; R=W-L; B=R-L; top=H-67; bottom=66
ink='#172332'; soft='#455363'; rule='#C9D3DD'; faint='#F2F5F7'; gold='#97510F';link='#175D79'
archive='https://doi.org/10.5281/zenodo.25645229'
specs=[
('01-carbon','Carbon-dwarf','Carbon stars  /  Astrometric orbits','#8B3E29','#F9F0EA'),
('02-clocks','Eclipse-timing','Eclipsing binaries  /  Light travel time','#006660','#E9F5F2'),
('03-survey','Gaia-search','Stellar multiplicity  /  Catalogue search','#244E89','#EBF1FA')]
def col(c):
    return HexColor(c)
def txt(x,y,s,font='Sans',size=9.6,color=ink,align='left',room=None):
    if room is not None:
        size=min(size,size*(room-1)/fm.stringWidth(s,font,size))
        assert size>7.5,(s,size)
    pdf.setFillColor(col(color));pdf.setFont(font,size)
    {'left':pdf.drawString,'right':pdf.drawRightString,'middle':pdf.drawCentredString}[align](x,y,s)
def line(x,y,x2,y2,c=rule,w=.6):
    pdf.setStrokeColor(col(c));pdf.setLineWidth(w);pdf.line(x,y,x2,y2)
def rect(x,y,w,h,c):
    pdf.setFillColor(col(c));pdf.rect(x,y,w,h,stroke=0,fill=1)
def dot(x,y,c,fill=True,r=3):
    pdf.setLineWidth(1.3);pdf.setStrokeColor(col(c));pdf.setFillColor(col(c if fill else '#FFFFFF'));pdf.circle(x,y,r,stroke=1,fill=1)
def draw_frame(i):
    txt(L,H-42,shortname.upper(),'Strong',9,accent)
    txt(R,H-42,'WILLY NILSSON','Strong',9,soft,'right')
    line(L,H-51,R,H-51,rule,.68)
    line(L,50,R,50)
    txt(L,33,'Author draft  /  26 December 2026','Sans',9,soft)
    txt(R-54,33,'Data and code   10.5281/zenodo.25645229','Sans',9,link,'right')
    pdf.linkURL(archive,(R-233,28,R-53,44),relative=0,thickness=0)
    txt(R,33,str(i)+' / 5','Strong',9.5,accent,'right')
def graph(kind,data,y,h):
    line(L,y,R,y,rule,.65)
    rows=data[1:]
    if kind=='carbon':
        a=L+105; b=R-112
        txt(L,y-16,'Sample','Strong',9,soft)
        txt(L+91,y-16,'Visits','Strong',9,soft,'right')
        txt(a,y-16,'Gain over cubic motion','Strong',9,accent)
        txt(R-64,y-16,'Gain','Strong',9,accent,'right')
        txt(R,y-16,'Cubic 99%','Strong',9,gold,'right')
        for v in range(0,401,100):
            x=a+(b-a)*v/400
            line(x,y-25,x,y-h+20,rule,.45)
            txt(x,y-h+6,str(v),'Sans',8.4,soft,'middle')
        for j,(s,n,g,t) in enumerate(rows):
            cy=y-26-(h-47)*(j+.5)/4
            txt(L,cy-3,s,'Strong',9.7)
            txt(L+88,cy-3,n,'Sans',9.7,soft,'right')
            rect(a,cy-4,(b-a)*float(g)/400,8,accent)
            tx=a+(b-a)*float(t)/400
            line(tx,cy-7,tx,cy+7,'#FFFFFF',3.6);line(tx,cy-7,tx,cy+7,'#C77A18',2)
            txt(R-64,cy-3,g,'Strong',9.6,accent,'right')
            txt(R,cy-3,t,'Sans',9.6,gold,'right')
    elif kind=='clocks':
        a=L+133;b=R-112
        txt(L,y-15,'Target','Strong',9,soft)
        txt(L+76,y-15,'Method','Strong',9,soft)
        txt(a,y-15,'Prediction error (s)','Strong',9,soft)
        dot(R-97,y-12,soft,False,2.4);txt(R-90,y-15,'Zero','Strong',9,soft)
        dot(R-45,y-12,accent,True,2.4);txt(R,y-15,'Positive','Strong',9,accent,'right')
        for v in range(0,401,100):
            x=a+(b-a)*v/450
            line(x,y-22,x,y-h+18,rule,.45)
            txt(x,y-h+5,str(v),'Sans',8.3,soft,'middle')
        prev=None
        for j,(name,how,z,p) in enumerate(rows):
            cy=y-22-(h-40)*(j+.5)/6
            if prev!=name:
                if prev:line(L,y-22-(h-40)*.5,R,y-22-(h-40)*.5)
                txt(L,cy-3,name,'Strong',9.4,ink,room=73);prev=name
            txt(L+76,cy-3,how,'Sans',9.5)
            zx=a+(b-a)*float(z)/450
            px=a+(b-a)*float(p)/450
            dy=3.1 if abs(zx-px)<7 else 0
            line(zx,cy+dy,px,cy-dy,'#80A39F',1.8)
            dot(zx,cy+dy,soft,False,3.0);dot(px,cy-dy,accent,True,2.5)
            txt(R-69,cy-3,z,'Sans',9.5,soft,'right')
            txt(R,cy-3,p,'Strong',9.5,accent,'right')
    else:
        colors=['#1F4574','#4275A8','#ADCFE3','#F5D6A4']
        a=L+65;b=R-53
        txt(L,y-16,'Sample','Strong',9.2,soft)
        txt(R,y-16,'Pairs','Strong',9.2,soft,'right')
        for idx,(name,offset) in enumerate(zip(data[0][1:5],(0,92,155,241))):
            rect(a+offset,y-16,9,9,colors[idx])
            txt(a+offset+14,y-15.5,name,'Sans',9.3,ink)
        for j,row in enumerate(rows):
            cy=y-26-(j+.5)*(h-29)/2
            txt(L,cy-3,row[0],'Strong',9.8)
            txt(R,cy-3,row[-1],'Strong',10.2,ink,'right')
            x=a
            for i,num in enumerate(row[1:5]):
                w=(b-a)*int(num)/int(row[-1])
                rect(x,cy-10,w-.8,20,colors[i])
                txt(x+w*.5,cy-3,num,'Strong',9.7,'#FFFFFF' if i<=1 else ink,'middle')
                x+=w
    line(L,y-h,R,y-h,rule,.65)
def table(rows,y,rh,ts):
    cols=list(zip(*rows))
    natural=[max(fm.stringWidth(s,'Strong' if j==0 else 'Sans',ts) for j,s in enumerate(c)) for c in cols]
    if sum(natural)+len(cols)*14>B:
        ratio=(B-len(cols)*14)/sum(natural)
        ts*=ratio;natural=[d*ratio for d in natural]
    assert ts>8,(rows[0],ts)
    pad=(B-sum(natural))/len(cols)
    for j,row in enumerate(rows):
        if j==0:rect(L,y-rh,B,rh,tint)
        x=L
        for k,entry in enumerate(row):
            width=natural[k]+pad
            txt(x+6 if k==0 else x+width-6,y-rh*.5-ts*.35,entry,'Strong' if j==0 else 'Sans',ts,accent if j==0 else ink,'left' if k==0 else 'right',width-11)
            x+=width
        y-=rh;line(L,y,R,y,rule,.47)
def blocks(page):
    lines=[x.strip() for x in page.splitlines() if x.strip()];out=[];i=0
    while i<len(lines):
        s=lines[i];i+=1
        if s.startswith('<!-- chart:') or s.startswith('|'):
            kind='chart' if s.startswith('<!--') else 'table'
            if kind=='table':i-=1
            r=[]
            while i<len(lines) and lines[i].startswith('|'):
                row=[x.strip() for x in lines[i].strip('|').split('|')];i+=1
                if row[0]!='---':r.append(row)
            if kind=='chart':
                assert lines[i]=='<!-- /chart -->'
                i+=1
            out.append((kind,r));continue
        if s.startswith('# '):out.append(('title',s[2:]))
        elif s.startswith('## '):out.append(('heading',s[3:]))
        elif s=='Willy Nilsson':out.append(('author',s))
        elif s.startswith(('Table ','Figure ')):out.append(('caption',s))
        elif re.match(r'^\[\d+\]',s):out.append(('ref',s))
        elif s.startswith('Δt'):out.append(('math',s))
        else:out.append(('para',s))
    return out
def layout(seq,f,g,draw=False):
    y=top;gap=g;refmode=False
    for j,(kind,content) in enumerate(seq):
        if j:
            y-=gap*dict(title=0,heading=1.48,caption=.53,para=.95,ref=.54,table=1.0,chart=1.07,author=.88,math=.65)[kind]
            if seq[j-1][0]=='heading':y+=.19*gap
        if kind=='chart':
            name=folder.split('-')[1];h={'carbon':142,'clocks':167,'survey':102}[name]*f/11.6
            if draw:graph(name,content,y,h)
        elif kind=='table':
            rh=f*2.01
            if draw:table(content,y,rh,f*.913)
            h=rh*len(content)
        else:
            font,fs,lh,c,indent='Text',f,1.395,ink,0
            if kind=='title':font,fs,lh,c='Heavy',23.3,1.18,ink
            if kind=='author':font,fs,lh,c='Strong',12.1,1.2,soft
            if kind=='heading':
                if content=='References':refmode=True
                font,fs,lh,c='Strong',15.8 if j==0 else 13.4,1.2,accent
                if fm.stringWidth(content,font,fs)>B:fs=min(fs,B/fm.stringWidth(content,font,1))
            if kind=='caption':font,fs,lh,c='Sans',f*.88,1.29,soft
            if kind=='math':font,fs,lh,c='Text',f*1.07,1.5,accent
            if kind=='ref':font,fs,lh,c,indent='Sans',min(f*.91,10.6),1.25,ink,23
            if refmode and kind=='para':font,fs,lh,c='Sans',f*.9,1.28,soft
            s=html.escape(content,quote=False).replace('^512','<super>512</super>')
            s=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',lambda m:f'<link href="{m[2]}" color="{link}">{m[1]}</link>',s)
            if kind=='caption':s=re.sub(r'^(.*?\d+\.)',r'<b>\1</b>',s)
            if kind=='ref':s=re.sub(r'^\[\d+\] ','',s)
            if kind=='heading':s=re.sub(r'^(\d+)\s+',r'\1&#160;&#160;&#160;',s)
            p=Paragraph(s,ParagraphStyle('copy',fontName=font,fontSize=fs,leading=fs*lh,textColor=col(c),alignment=1 if kind=='math' else 0,splitLongWords=0,spaceShrinkage=0))
            w,h=p.wrap(B-indent,900)
            if draw:
                if kind=='ref':txt(L,y-fs,content.split(' ')[0],'Strong',fs*.98,accent)
                p.drawOn(pdf,L+indent,y-h)
                for ln in p.blPara.lines:
                    excess=ln[0] if isinstance(ln,tuple) else ln.extraSpace
                    assert excess>-.5,(kind,content,excess)
        y-=h
    return y
for folder,name,shortname,accent,tint in specs:
    path=ROOT/folder
    src=(path/'manuscript.md').read_text()
    pdf=canvas.Canvas(str(path/(name+'.pdf')),pagesize=A4,pageCompression=1,invariant=1)
    pdf.setTitle(src.splitlines()[0][2:]);pdf.setAuthor('Willy Nilsson')
    pdf.setSubject('Author draft. Reproducible analysis and observational limitations.')
    pages=src.split('\n---\n')
    assert len(pages)==5
    for i,page in enumerate(pages,1):
        seq=blocks(page)
        options=[]
        for k in range(25):
            f=round(11.9-.1*k,2)
            y0=layout(seq,f,0)
            gap=min(16,(y0-bottom)/(y0-layout(seq,f,1)))
            if gap>=6.8:options.append((abs(f-11.65)+.076*abs(11-gap),f,gap))
            if gap>=12.5 and f<=11.5:break
        assert options,(folder,i)
        _,f,gap=min(options)
        pdf.bookmarkPage('p'+str(i));pdf.addOutlineEntry(seq[0][1],'p'+str(i))
        draw_frame(i)
        end=layout(seq,f,gap,True)
        print(name,i,f,round(gap,2),round(end,1))
        assert end>=bottom-.1
        pdf.showPage()
    pdf.save()
