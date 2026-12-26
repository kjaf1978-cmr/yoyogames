# Listes « Blinkered » (CC0) pour l'italien, l'indonésien, le swahili et l'arabe -> alphabet des jetons.
# Format source : une ligne d'en-tête « #… », puis « MOT » ou « MOTPLIÉ<TAB>forme d'origine ».
import sys, unicodedata
lang, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
ALPHA = {
 'it': set('ABCDEFGHILMNOPQRSTUVZ'),
 'id': set('ABCDEFGHIJKLMNOPRSTUVWYZ'),
 'sw': set('ABCDEFGHIJKLMNOPRSTUVWYZ'),
 'ar': set('البتثجحخدذرزسشصضطظعغفقكمنهوي') | set('أؤئء') | {'ا'},
}[lang]
AR_FOLD = {'إ':'أ', 'آ':'ا', 'ة':'ه', 'ى':'ي', 'ٱ':'ا'}   # lettres sans jeton propre
def fold_latin(w):
    d=unicodedata.normalize('NFD',w)
    return ''.join(c for c in d if unicodedata.category(c)!='Mn').upper()
def fold_ar(w):
    w=''.join(c for c in w if unicodedata.category(c)!='Mn' and c!='ـ')   # voyelles brèves, chadda, tatwil
    return ''.join(AR_FOLD.get(c,c) for c in w)
seen=set()
for line in open(src,encoding='utf-8'):
    line=line.rstrip('\n')
    if not line or line.startswith('#'): continue
    w=line.split('\t')[0].strip()
    W=fold_ar(w) if lang=='ar' else fold_latin(w)
    if not (2<=len(W)<=15) or any(c not in ALPHA for c in W): continue
    if lang!='ar' and not set(W)&set('AEIOU'): continue          # sigles sans voyelle
    seen.add(W)
open(dst,'w',encoding='utf-8').write('\n'.join(sorted(seen)))
print(lang,len(seen))
