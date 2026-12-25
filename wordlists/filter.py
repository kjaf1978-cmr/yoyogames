# Normalise une liste brute (hunspell déployé) vers l'alphabet des jetons d'une langue.
import sys, unicodedata, re
lang, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
KEEP = {  # lettres à diacritique qui sont de vrais jetons (ne pas replier)
 'es': 'Ñ', 'pt': 'Ç', 'sv': 'ÅÄÖ', 'nl': '', 'ru': '',
}[lang]
ALPHA = {
 'es': set('ABCDEFGHIJLMNOPQRSTUVXYZÑ') | {'\ue001','\ue002','\ue003'},
 'pt': set('ABCDEFGHIJLMNOPQRSTUVXZÇ'),
 'nl': set('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),
 'sv': set('ABCDEFGHIJKLMNOPRSTUVXYZÅÄÖ'),
 'ru': set('АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'),
}[lang]
def fold(w):
    out=[]
    for ch in w:
        if ch in KEEP: out.append(ch); continue
        d=unicodedata.normalize('NFD',ch)
        base=''.join(c for c in d if unicodedata.category(c)!='Mn')
        out.append(base)
    return ''.join(out)
seen=set(); n=0
with open(src,encoding='utf-8',errors='ignore') as f:
    for line in f:
        w=line.strip().split('/')[0]
        if not w or w!=w.lower(): continue                    # noms propres (même dans un composé) exclus
        if not w.isalpha(): continue                          # traits d'union, apostrophes, chiffres
        W=w.upper()
        if lang=='ru': W=W.replace('Ё','Е')                  # Ё ≡ Е pour la vérification
        W=fold(W) if lang!='ru' else W
        if lang=='es':
            W=W.replace('CH','\ue001').replace('LL','\ue002').replace('RR','\ue003')
        if not (2<=len(W)<=15): continue
        if any(c not in ALPHA for c in W): continue
        if lang in ('es','sv') and not set(W)&set('AEIOUYÅÄÖ'): continue   # sigles sans voyelle (DM, VD, KM…)
        if lang=='sv' and W in {'CA','OSV','ETC','PGA','INKL','EXKL','JFR','RESP','DVS'}: continue  # abréviations courantes
        seen.add(W)
with open(dst,'w',encoding='utf-8') as o:
    o.write('\n'.join(sorted(seen)))
print(lang, len(seen))
