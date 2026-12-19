import os,csv,json,re
e=os.environ
s=e["MAKEFUN_INPUT_DIR"]
n,=os.listdir(s)
g={}
for x in csv.reader(open(s+"/"+n)):
 if 3==len(x)and x[1]and re.match('-?[0-9]+\\Z',x[2]):a=g.setdefault(x[1],[0,0]);a[0]+=1;a[1]+=int(x[2])
open(e["MAKEFUN_OUTPUT_DIR"]+"/"+n[:-2]+"out","w").write("".join('{"group":%s,"count":%d,"sum":%d}\n'%(json.dumps(k),*g[k]) for k in sorted(g)))
