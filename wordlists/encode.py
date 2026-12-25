# Front coding + gzip + base64 des listes (format lu par tlUnfront / CompactDict).
import gzip,base64,hashlib,json,sys
meta=json.load(open('meta.json'))
for l in sys.argv[1:]:
    ws=sorted(set(w for w in open(l+'.txt',encoding='utf-8').read().split('\n') if w))
    out=[];prev=''
    for w in ws:
        k=0;m=min(len(w),len(prev))
        while k<m and w[k]==prev[k]: k+=1
        out.append(chr(48+k)+w[k:]);prev=w
    b=base64.b64encode(gzip.compress('\n'.join(out).encode(),9,mtime=0)).decode()
    open(l+'.b64','w').write(b)
    meta[l]={'n':len(ws),'b64':len(b),'sha':hashlib.sha256(b.encode()).hexdigest()[:16]}
    print(l,meta[l])
json.dump(meta,open('meta.json','w'),indent=1)
