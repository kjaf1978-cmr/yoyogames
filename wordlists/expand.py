# Déploie un dictionnaire hunspell (.aff/.dic) en formes complètes (outil de construction, non livré dans l'appli).
import sys
from spylls.hunspell import Dictionary
base, out = sys.argv[1], sys.argv[2]
d=Dictionary.from_files(base); a=d.aff
NEED=a.NEEDAFFIX; ONLY=a.ONLYINCOMPOUND; FORB=a.FORBIDDENWORD; CIRC=a.CIRCUMFIX
SFX=a.SFX or {}; PFX=a.PFX or {}
def ok_s(r,w): return (not r.strip or w.endswith(r.strip)) and r.cond_regexp.search(w)
def ok_p(r,w): return (not r.strip or w.startswith(r.strip)) and r.cond_regexp.search(w)
def ap_s(r,w): return (w[:len(w)-len(r.strip)] if r.strip else w)+r.add
def ap_p(r,w): return r.add+(w[len(r.strip):] if r.strip else w)
def bad(fl): return (ONLY and ONLY in fl) or (FORB and FORB in fl)
forms=set(); forb=set()
for wd in d.dic.words:
    st=wd.stem; fl=wd.flags
    if FORB and FORB in fl: forb.add(st); continue
    if ONLY and ONLY in fl: continue
    if not (NEED and NEED in fl): forms.add(st)
    sf=[]
    for f in fl:
        for r in SFX.get(f,()):
            if not ok_s(r,st): continue
            w1=ap_s(r,st); rf=r.flags or set()
            if bad(rf): continue
            circ1 = CIRC and CIRC in rf
            if not (NEED and NEED in rf) and not circ1: forms.add(w1)
            sf.append((w1,r,circ1))
            for f2 in rf:                                   # 2e niveau de suffixe
                for r2 in SFX.get(f2,()):
                    if ok_s(r2,w1) and not bad(r2.flags or set()) and not (NEED and NEED in (r2.flags or set())):
                        forms.add(ap_s(r2,w1))
    for f in fl:
        for p in PFX.get(f,()):
            pf=p.flags or set()
            if bad(pf): continue
            circp = CIRC and CIRC in pf
            if ok_p(p,st):
                w2=ap_p(p,st)
                if not (NEED and NEED in pf) and not circp: forms.add(w2)
                for f2 in pf:                                # suffixe porté par le préfixe
                    for r2 in SFX.get(f2,()):
                        if ok_s(r2,w2) and not bad(r2.flags or set()): forms.add(ap_s(r2,w2))
            if p.crossproduct:
                for (w1,r,circ1) in sf:
                    if r.crossproduct and ok_p(p,w1) and (bool(circ1)==bool(circp)):
                        forms.add(ap_p(p,w1))
forms-=forb
with open(out,'w',encoding='utf-8') as o: o.write('\n'.join(forms))
print(base.split('/')[-3], len(forms))
