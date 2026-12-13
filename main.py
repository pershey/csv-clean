import os,re,json
E=os.environ.get
I=E('MAKEFUN_INPUT_DIR','/input')
f=os.listdir(I)[0]
R=[];r=[]
for q,u,s in re.findall('[ \t]*(?:"((?:[^"]|"")*)"|([^,\r\n]*?))[ \t]*(,|\r?\n|$)',open(I+'/'+f,'rb').read().decode()):
 r+=[q.replace('""','"')or u or None]
 if','!=s:
  if any(r):R+=[r]
  r=[]
H=R and R[0]
open(E('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(json.dumps([dict(zip(H,x+[None]*len(H)))for x in R[1:]]))
