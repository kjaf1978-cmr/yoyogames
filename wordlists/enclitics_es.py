# Ajoute aux formes espagnoles les pronoms enclitiques (règle de grammaire, pas de source externe) :
# infinitif ou gérondif + me/te/se/nos/os/lo/la/los/las/le/les (+ 2e pronom : me lo, se las…).
import sys
src=sys.argv[1]
D=lambda w:w.replace('CH','\ue001').replace('LL','\ue002').replace('RR','\ue003')
U=lambda w:w.replace('\ue001','CH').replace('\ue002','LL').replace('\ue003','RR')
S=set(U(w) for w in open(src,encoding='utf-8').read().split())
A=['ME','TE','SE','NOS','OS']; B=['LO','LA','LOS','LAS','LE','LES']; B2=['LO','LA','LOS','LAS']
new=set()
for w in S:
    for inf,ger in (('AR','ANDO'),('ER','IENDO'),('IR','IENDO')):
        if w.endswith(inf) and len(w)>2:
            g=w[:-2]+ger
            if g not in S: continue          # vrai verbe : son gérondif est attesté
            for base in (w,g):
                for p in A+B: new.add(base+p)
                for a in A:
                    for b in B2: new.add(base+a+b)
    if w[-2:] in ('ER','IR') and w[:-2]+'YENDO' in S:   # leer→leyendo, oír→oyendo
        g=w[:-2]+'YENDO'
        for p in A+B: new.add(g+p)
out=set(open(src,encoding='utf-8').read().split())
added=0
for w in new:
    x=D(w)
    if 2<=len(x)<=15 and x not in out: out.add(x); added+=1
open(src,'w',encoding='utf-8').write('\n'.join(sorted(out)))
print('enclitiques ajoutés',added,'total',len(out))
