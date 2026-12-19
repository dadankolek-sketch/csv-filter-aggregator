import os,csv,json,re
e=os.environ
d=e["MAKEFUN_INPUT_DIR"]
n,=os.listdir(d)
t={}
for x in csv.reader(open(d+"/"+n)):
 if 3==len(x)and x[1]and re.match('-?[0-9]+\\Z',x[2]):a=t.setdefault(x[1],[0,0]);a[0]+=1;a[1]+=int(x[2])
open(e["MAKEFUN_OUTPUT_DIR"]+"/"+n[:-2]+"out","w").write("".join('{"group":%s,"count":%d,"sum":%d}\n'%(json.dumps(k),*t[k]) for k in sorted(t)))
