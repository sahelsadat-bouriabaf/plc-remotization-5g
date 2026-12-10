import subprocess,json,re,sys
sys.argv=['x']
import build
entries,figs,tabs=build.build({}, 'thesis_pass.docx')
subprocess.run('soffice --headless --convert-to pdf thesis_pass.docx >/dev/null 2>&1',shell=True)
n=int(re.search(r'Pages:\s+(\d+)',subprocess.run('pdfinfo thesis_pass.pdf',shell=True,capture_output=True,text=True).stdout).group(1))
pages=[]
for i in range(1,n+1):
    t=subprocess.run(['pdftotext','-f',str(i),'-l',str(i),'-layout','thesis_pass.pdf','-'],capture_output=True,text=True).stdout
    pages.append([' '.join(l.split()) for l in t.split('\n') if l.strip()])
norm=lambda s:' '.join(s.split())
# body start
start=None
for i,ls in enumerate(pages):
    if ls and ls[0]=='1 Introduction': start=i;break
assert start is not None
res={}; cur=start
for lvl,num,title in entries:
    target=norm((num+' ' if num else '')+title)
    for i in range(cur,n):
        if any(l==target for l in pages[i]) : res[f"{lvl}|{num or ''}|{title}"]=str(i-start+1); cur=i;break
    else: print('MISS',target)
for kind,items in(('fig',figs),('tab',tabs)):
    for b in items:
        num=b[3] if kind=='fig' else b[4]
        pre=('Figure ' if kind=='fig' else 'Table ')+num+':'
        for i in range(start,n):
            if any(l.startswith(pre) for l in pages[i]): res[f'{kind}|{num}']=str(i-start+1);break
        else: print('MISS',pre)
json.dump(res,open('pages.json','w'),indent=0)
print('pages',n,'body start phys',start+1,'entries',len(res))
