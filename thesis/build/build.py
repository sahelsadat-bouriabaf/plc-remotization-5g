import re,sys,glob,json,os
from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH,WD_COLOR_INDEX,WD_TAB_ALIGNMENT,WD_TAB_LEADER,WD_BREAK
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image

FONT="Times New Roman"
TW=14.5
FIGW={'arch_1plc':13.5,'arch_5plc':13.5,'classification':11.5,'monitor_fsm':13.5,'delay_vs_pl':9.5,'scaling':10.5,'schedule':13,'timestamps':13.5,'cal_p50_p99':13.5,'delay_split':14,'e6_vs_5g':14.2,'miss_per_run':12,'e8_effect':14.2,'e8_timeline':14.2}

def read_md():
    parts=[]
    for f in sorted(glob.glob('content/0*.md')):
        if f.endswith('09_refs.md'): continue
        parts.append((os.path.basename(f),open(f).read()))
    return parts

# ---------- parse into blocks ----------
def parse(txt):
    lines=txt.split("\n"); blocks=[]; i=0; para=[]
    def flush():
        nonlocal para
        if para: blocks.append(('p'," ".join(para))); para=[]
    while i<len(lines):
        l=lines[i]
        if l.startswith('# '): flush(); blocks.append(('h1',l[2:].strip()))
        elif l.startswith('## '): flush(); blocks.append(('h2',l[3:].strip()))
        elif l.startswith('- '):
            flush(); blocks.append(('li',l[2:].strip()))
        elif l.startswith('@fig '):
            flush(); k,c=l[5:].split('|',1); blocks.append(('fig',k.strip(),c.strip()))
        elif l.startswith('@table '):
            flush(); k,c=l[7:].split('|',1); rows=[]
            i+=1
            while i<len(lines) and lines[i].startswith('|'):
                rows.append([x.strip() for x in lines[i].strip().strip('|').split('|')]); i+=1
            blocks.append(('table',k.strip(),c.strip(),rows)); continue
        elif l.startswith('@code'):
            flush(); code=[]; i+=1
            while not lines[i].startswith('@end'): code.append(lines[i]); i+=1
            blocks.append(('code',code))
        elif l.strip()=='' : flush()
        else: para.append(l.strip())
        i+=1
    flush(); return blocks

# ---------- numbering ----------
def number(all_blocks):
    h1=0; h2=0; fig={}; tab={}; fc=0; tc=0; lab='0'; app=False
    out=[]
    for b in all_blocks:
        t=b[0]
        if t=='h1':
            title=b[1]
            if title=='Appendices': app=True; lab='A'; fc=tc=0; num=None
            elif title in('References',): num=None
            else: h1+=1; h2=0; lab=str(h1); fc=tc=0; num=str(h1)
            out.append(('h1',title,num)); continue
        if t=='h2':
            if app: out.append(('h2',b[1],None))
            else: h2+=1; out.append(('h2',b[1],f"{h1}.{h2}"))
            continue
        if t=='fig': fc+=1; fig[b[1]]=f"{lab}.{fc}"; out.append(b+(f"{lab}.{fc}",)); continue
        if t=='table': tc+=1; tab[b[1]]=f"{lab}.{tc}"; out.append(b+(f"{lab}.{tc}",)); continue
        out.append(b)
    return out,fig,tab

# ---------- docx helpers ----------
def setfont(run_or_style,size=None,bold=None,italic=None,name=FONT):
    f=run_or_style.font
    f.name=name
    el=run_or_style._element
    rpr=el.get_or_add_rPr() if hasattr(el,'get_or_add_rPr') else el.rPr
    rf=rpr.find(qn('w:rFonts'))
    if rf is None: rf=OxmlElement('w:rFonts'); rpr.insert(0,rf)
    for a in('w:ascii','w:hAnsi','w:eastAsia','w:cs'): rf.set(qn(a),name)
    if size: f.size=Pt(size)
    if bold is not None: f.bold=bold
    if italic is not None: f.italic=italic

def shade(el_pr,fill):
    sh=OxmlElement('w:shd'); sh.set(qn('w:val'),'clear'); sh.set(qn('w:color'),'auto'); sh.set(qn('w:fill'),fill); el_pr.append(sh)

def add_field(par,instr,cached='1',size=None):
    def r(x):
        run=par.add_run(); setfont(run,size); run._r.append(x); return run
    b=OxmlElement('w:fldChar'); b.set(qn('w:fldCharType'),'begin'); r(b)
    it=OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text=instr; r(it)
    s=OxmlElement('w:fldChar'); s.set(qn('w:fldCharType'),'separate'); r(s)
    run=par.add_run(cached); setfont(run,size)
    e=OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'),'end'); r(e)

INL=re.compile(r"(\[\[.*?\]\]|\*\*.*?\*\*)")
def inline(par,text,F,T,size=None,italic=None,bold=None):
    text=re.sub(r"\{F:(\w+)\}",lambda m:"Figure "+F[m.group(1)],text)
    text=re.sub(r"\{T:(\w+)\}",lambda m:"Table "+T[m.group(1)],text)
    for tok in INL.split(text):
        if not tok: continue
        if tok.startswith('[['):
            r=par.add_run('['+tok[2:-2]+']'); r.font.highlight_color=WD_COLOR_INDEX.YELLOW
        elif tok.startswith('**'):
            r=par.add_run(tok[2:-2]); r.bold=True
        else: r=par.add_run(tok)
        setfont(r,size,bold=(True if bold or tok.startswith('**') else None),italic=italic)

def borders(tbl,hdr=True):
    tblPr=tbl._tbl.tblPr
    b=OxmlElement('w:tblBorders')
    for side,val in(('top','single'),('bottom','single'),('left','nil'),('right','nil'),('insideH','single'),('insideV','nil')):
        e=OxmlElement('w:'+side); e.set(qn('w:val'),val)
        if val=='single': e.set(qn('w:sz'),'12' if side in('top','bottom') else '2'); e.set(qn('w:color'),'000000' if side in('top','bottom') else 'BBBBBB')
        b.append(e)
    tblPr.append(b)

def build(pages, outname):
    doc=Document()
    st=doc.styles
    n=st['Normal']; setfont(n,12); n.paragraph_format.line_spacing=1.5; n.paragraph_format.space_after=Pt(6); n.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    n.paragraph_format.widow_control=True
    h1=st['Heading 1']; setfont(h1,20,True); h1.font.color.rgb=RGBColor(0,0,0)
    h1.paragraph_format.space_before=Pt(0); h1.paragraph_format.space_after=Pt(24); h1.paragraph_format.keep_with_next=True; h1.paragraph_format.page_break_before=True; h1.paragraph_format.line_spacing=1.0; h1.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT
    h2=st['Heading 2']; setfont(h2,14,True); h2.font.color.rgb=RGBColor(0,0,0)
    h2.paragraph_format.space_before=Pt(18); h2.paragraph_format.space_after=Pt(8); h2.paragraph_format.keep_with_next=True; h2.paragraph_format.line_spacing=1.0; h2.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT
    h2.paragraph_format.tab_stops.add_tab_stop(Cm(1.2))
    h1.paragraph_format.tab_stops.add_tab_stop(Cm(1.2))
    cap=st['Caption']; setfont(cap,10.5,False,False); cap.font.color.rgb=RGBColor(0,0,0); cap.paragraph_format.line_spacing=1.0; cap.paragraph_format.space_before=Pt(4); cap.paragraph_format.space_after=Pt(12); cap.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    lb=st['List Bullet']; setfont(lb,12); lb.paragraph_format.line_spacing=1.5; lb.paragraph_format.space_after=Pt(3); lb.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    code=st.add_style('CodeBlock',WD_STYLE_TYPE.PARAGRAPH); code.base_style=n; setfont(code,9,name='Courier New'); code.paragraph_format.line_spacing=1.0; code.paragraph_format.space_after=Pt(0); code.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT; code.paragraph_format.left_indent=Cm(0.4)
    ft=st.add_style('FrontTitle',WD_STYLE_TYPE.PARAGRAPH); ft.base_style=n; setfont(ft,20,True); ft.paragraph_format.page_break_before=True; ft.paragraph_format.space_after=Pt(24); ft.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT; ft.paragraph_format.line_spacing=1.0; ft.paragraph_format.keep_with_next=True
    for nm,ind in(('TOC 1',0),('TOC 2',0.8)):
        s=st.add_style(nm,WD_STYLE_TYPE.PARAGRAPH); s.base_style=n; setfont(s,12,bold=(nm=='TOC 1')); s.paragraph_format.line_spacing=1.0; s.paragraph_format.space_after=Pt(3 if nm=='TOC 2' else 4); s.paragraph_format.space_before=Pt(6 if nm=='TOC 1' else 0); s.paragraph_format.left_indent=Cm(ind); s.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT
        s.paragraph_format.tab_stops.add_tab_stop(Cm(ind+(1.0 if nm=='TOC 1' else 1.2)))
        s.paragraph_format.tab_stops.add_tab_stop(Cm(TW),WD_TAB_ALIGNMENT.RIGHT,WD_TAB_LEADER.DOTS)
    lf=st.add_style('ListEntry',WD_STYLE_TYPE.PARAGRAPH); lf.base_style=n; setfont(lf,11.5); lf.paragraph_format.line_spacing=1.0; lf.paragraph_format.space_after=Pt(5); lf.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT
    lf.paragraph_format.left_indent=Cm(2.6); lf.paragraph_format.first_line_indent=Cm(-2.6)
    lf.paragraph_format.tab_stops.add_tab_stop(Cm(2.6)); lf.paragraph_format.tab_stops.add_tab_stop(Cm(TW),WD_TAB_ALIGNMENT.RIGHT,WD_TAB_LEADER.DOTS)
    rf=st.add_style('RefEntry',WD_STYLE_TYPE.PARAGRAPH); rf.base_style=n; setfont(rf,11.5); rf.paragraph_format.line_spacing=1.15; rf.paragraph_format.space_after=Pt(6); rf.paragraph_format.left_indent=Cm(1.1); rf.paragraph_format.first_line_indent=Cm(-1.1); rf.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT
    rf.paragraph_format.tab_stops.add_tab_stop(Cm(1.1))

    sec=doc.sections[0]
    sec.page_width=Cm(21); sec.page_height=Cm(29.7); sec.left_margin=Cm(3.5); sec.right_margin=Cm(3); sec.top_margin=Cm(3); sec.bottom_margin=Cm(3)

    # ---- content blocks
    allb=[]
    for name,txt in read_md(): allb+= parse(txt)
    refs=[l.split('\t',1) for l in open('content/09_refs.md').read().strip().split('\n')]
    nb,FIG,TAB=number(allb)
    F=FIG;T=TAB
    abstract=[b for b in nb if False]
    # ---- cover
    def cp(text,size=12,bold=False,after=0,before=0,italic=False,hl=False,caps=False):
        p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.line_spacing=1.15
        p.paragraph_format.space_after=Pt(after); p.paragraph_format.space_before=Pt(before)
        for tok in re.split(r"(\[\[.*?\]\])",text):
            if not tok: continue
            if tok.startswith('[['):
                r=p.add_run('['+tok[2:-2]+']'); r.font.highlight_color=WD_COLOR_INDEX.YELLOW
            else: r=p.add_run(tok)
            setfont(r,size,bold,italic)
        return p
    import os
    if os.path.exists('unibo_logo.png'):
        lp=doc.add_paragraph(); lp.alignment=WD_ALIGN_PARAGRAPH.CENTER; lp.paragraph_format.space_after=Pt(10)
        lp.add_run().add_picture('unibo_logo.png',width=Cm(6.0))
    cp("SCHOOL OF ENGINEERING",13,False,after=4)
    cp("Department of Electrical, Electronic and Information Engineering “Guglielmo Marconi” – DEI",11,False,after=4)
    cp("Master’s Degree in Telecommunications Engineering",13,True,after=50)
    cp("MASTER’S THESIS",12,False,after=24)
    cp("Measurement-Based Remotization of PLC Tasks over an Emulated 5G Network",22,True,after=90)
    tb=doc.add_table(rows=1,cols=2); tb.autofit=False
    L,R=tb.rows[0].cells; L.width=Cm(7.5); R.width=Cm(8)
    for cell,head,lines in((L,"Candidate",["Sahelsadat Bouriabaf"]),(R,"Supervisor",["Prof. Roberto Verdone"])):
        cell.paragraphs[0].text=''
        p=cell.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.LEFT; p.paragraph_format.line_spacing=1.15; r=p.add_run(head); setfont(r,11,italic=True)
        for ln in lines:
            p=cell.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.LEFT; p.paragraph_format.line_spacing=1.15
            for tok in re.split(r"(\[\[.*?\]\])",ln):
                if not tok: continue
                if tok.startswith('[['): r=p.add_run('['+tok[2:-2]+']'); r.font.highlight_color=WD_COLOR_INDEX.YELLOW
                else: r=p.add_run(tok)
                setfont(r,13,bold=True)
    cp("",12,after=70)
    cp("Research carried out at WiLab (CNIT)",11,italic=True,after=8)
    cp("Academic year 2025/2026 – Graduation session: February 2027",12,after=0)

    # ---- front matter section
    s2=doc.add_section(WD_SECTION.NEW_PAGE)
    def pgnum(section,fmt,start):
        sp=section._sectPr
        for e in sp.findall(qn('w:pgNumType')): sp.remove(e)
        pg=OxmlElement('w:pgNumType'); pg.set(qn('w:fmt'),fmt); pg.set(qn('w:start'),str(start)); sp.append(pg)
    pgnum(s2,'lowerRoman',1)
    def footer(section):
        section.footer.is_linked_to_previous=False
        p=section.footer.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.text=''
        add_field(p,' PAGE ','1',10)
    footer(s2)
    # abstract
    p=doc.add_paragraph("Abstract",style='FrontTitle'); p.paragraph_format.page_break_before=False
    ab=open('content/00_abstract.md').read().strip().split("\n\n")
    for t in ab:
        q=doc.add_paragraph(); inline(q,t.replace("\n"," "),F,T)
    doc.add_paragraph("Acknowledgements",style='FrontTitle')
    for t_ in ["To those who believed in me from the start.",
        "Your trust came long before there was anything to show for it, and it carried me through the moments in which the experiments failed, the machine froze and the deadline seemed out of reach. This thesis is as much yours as it is mine."]:
        q=doc.add_paragraph(); inline(q,t_,F,T)
    # contents
    toc_entries=[]
    for b in nb:
        if b[0]=='h1' and b[1]!='Abstract' and not b[1].startswith('__'):
            toc_entries.append(('h1',b[2],b[1]))
        elif b[0]=='h2': toc_entries.append(('h2',b[2],b[1]))
    doc.add_paragraph("Contents",style='FrontTitle')
    first=True
    for idx,(lvl,num,title) in enumerate(toc_entries):
        key=f"{lvl}|{num or ''}|{title}"
        pn=pages.get(key,'0')
        para=doc.add_paragraph(style='TOC 1' if lvl=='h1' else 'TOC 2')
        if first:
            def rr(x):
                run=para.add_run(); run._r.append(x)
            b1=OxmlElement('w:fldChar'); b1.set(qn('w:fldCharType'),'begin'); rr(b1)
            it=OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text=' TOC \\o "1-2" \\h \\z \\u '; rr(it)
            s=OxmlElement('w:fldChar'); s.set(qn('w:fldCharType'),'separate'); rr(s); first=False
        label=(num+'\t' if num else '')+title
        r=para.add_run(label+'\t'+pn)
        if idx==len(toc_entries)-1:
            e=OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'),'end'); rr2=para.add_run(); rr2._r.append(e)
    # list of figures / tables
    figs=[b for b in nb if b[0]=='fig']; tabs=[b for b in nb if b[0]=='table']
    doc.add_paragraph("List of Figures",style='FrontTitle')
    for b in figs:
        cap_=re.sub(r"\{[FT]:\w+\}","",b[2]); short=re.split(r"(?<=[a-z\)])\. ",cap_)[0].rstrip('.')
        q=doc.add_paragraph(style='ListEntry'); q.add_run(f"Figure {b[3]}\t{short}\t{pages.get('fig|'+b[3],'0')}")
    doc.add_paragraph("List of Tables",style='FrontTitle')
    for b in tabs:
        short=re.split(r"(?<=[a-z\)])\. ",b[2])[0].rstrip('.')
        q=doc.add_paragraph(style='ListEntry'); q.add_run(f"Table {b[4]}\t{short}\t{pages.get('tab|'+b[4],'0')}")

    doc.add_paragraph("List of Abbreviations",style='FrontTitle')
    for l in open('content/00b_abbrev.tsv').read().strip().split("\n"):
        k,v=l.split("\t"); q=doc.add_paragraph(style='ListEntry'); q.paragraph_format.left_indent=Cm(3); q.paragraph_format.first_line_indent=Cm(-3); q.paragraph_format.tab_stops.add_tab_stop(Cm(3)); r=q.add_run(k+"\t"); r.bold=True; q.add_run(v)
    # ---- body
    s3=doc.add_section(WD_SECTION.NEW_PAGE); pgnum(s3,'decimal',1); footer(s3)
    first_h1=True; inlist=False
    for b in nb:
        t=b[0]
        if t=='h1' and b[1]=='Abstract': continue
        if t=='h1':
            title=b[1]; num=b[2]
            p=doc.add_paragraph(style='Heading 1')
            if first_h1: first_h1=False
            p.add_run((num+'\t' if num else '')+title)
        elif t=='h2':
            p=doc.add_paragraph(style='Heading 2'); p.add_run((b[2]+'\t' if b[2] else '')+b[1])
        elif t=='p':
            p=doc.add_paragraph(); inline(p,b[1],F,T)
        elif t=='li':
            p=doc.add_paragraph(style='List Bullet'); inline(p,b[1],F,T)
        elif t=='fig':
            im=f"figs/{b[1]}.png"; w=FIGW.get(b[1],13)
            p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.keep_with_next=True; p.paragraph_format.space_before=Pt(10); p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.0
            p.add_run().add_picture(im,width=Cm(w))
            c=doc.add_paragraph(style='Caption'); r=c.add_run(f"Figure {b[3]}: "); setfont(r,10.5,True); inline(c,b[2],F,T,10.5)
        elif t=='table':
            rows=b[3]; ncol=len(rows[0])
            c=doc.add_paragraph(style='Caption'); c.paragraph_format.keep_with_next=True; c.paragraph_format.space_before=Pt(10); c.paragraph_format.space_after=Pt(4)
            r=c.add_run(f"Table {b[4]}: "); setfont(r,10.5,True); inline(c,b[2],F,T,10.5)
            tbl=doc.add_table(rows=len(rows),cols=ncol); tbl.autofit=False; tbl.alignment=1
            borders(tbl)
            lens=[max(len(re.sub(r"\[\[|\]\]","",rw[j])) for rw in rows) for j in range(ncol)]
            wts=[min(max(l,6),42)**0.8 for l in lens]; tot=sum(wts); widths=[TW*w/tot for w in wts]
            short=[all(len(rw[j])<=18 for rw in rows) for j in range(ncol)]
            for ri,rw in enumerate(rows):
                tr=tbl.rows[ri]
                trPr=tr._tr.get_or_add_trPr(); cs=OxmlElement('w:cantSplit'); trPr.append(cs)
                if ri==0:
                    th=OxmlElement('w:tblHeader'); trPr.append(th)
                for j,txt in enumerate(rw):
                    cell=tr.cells[j]; cell.width=Cm(widths[j]); cell.paragraphs[0].text=''
                    pp=cell.paragraphs[0]; pp.paragraph_format.line_spacing=1.0; pp.paragraph_format.space_after=Pt(2); pp.paragraph_format.space_before=Pt(2)
                    pp.alignment=WD_ALIGN_PARAGRAPH.CENTER if (short[j] and j>0) else WD_ALIGN_PARAGRAPH.LEFT
                    if ri<len(rows)-1: pp.paragraph_format.keep_with_next=True
                    inline(pp,txt,F,T,10,bold=(ri==0))
                    if ri==0: shade(cell._tc.get_or_add_tcPr(),'E7E7E7')
            sp=doc.add_paragraph(); sp.paragraph_format.space_after=Pt(6); sp.paragraph_format.line_spacing=0.6
        elif t=='code':
            for ln in b[1]:
                p=doc.add_paragraph(style='CodeBlock'); p.add_run(ln if ln else ' ')
                shade(p._p.get_or_add_pPr(),'F2F2F2')
            sp=doc.add_paragraph(); sp.paragraph_format.space_after=Pt(4); sp.paragraph_format.line_spacing=0.6
        if t=='h1' and b[1]=='Appendices':
            pass
    # references
    p=doc.add_paragraph(style='Heading 1'); p.add_run('References')
    for num,txt in refs:
        q=doc.add_paragraph(style='RefEntry'); q.add_run(f"[{num}]\t")
        for tok in re.split(r"(\[\[.*?\]\])",txt):
            if not tok: continue
            if tok.startswith('[['): r=q.add_run('['+tok[2:-2]+']'); r.font.highlight_color=WD_COLOR_INDEX.YELLOW
            else: r=q.add_run(tok)
            setfont(r,11.5)
    doc.core_properties.title="Measurement-Based Remotization of PLC Tasks over an Emulated 5G Network"
    doc.core_properties.author="Sahelsadat Bouriabaf"
    doc.save(outname)
    return toc_entries,figs,tabs

if __name__=='__main__':
    pages=json.load(open('pages.json')) if os.path.exists('pages.json') and len(sys.argv)>1 and sys.argv[1]=='final' else {}
    build(pages,'thesis_pass.docx')
