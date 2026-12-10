import json,re
D=json.load(open('/home/claude/thesis/src_sections.json'))
def S(h, subs=()):
    for k,v in D.items():
        if k.startswith(h+' ') or k==h:
            t=v
            for a,b in subs:
                assert a in t,(h,a)
                t=t.replace(a,b)
            return t.strip()
    raise KeyError(h)
def out(name,txt):
    open(f'/home/claude/thesis/content/{name}.md','w').write(txt.strip()+"\n")
