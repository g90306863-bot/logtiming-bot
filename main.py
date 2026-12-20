import os,re;g=os.getenv
d=g('MAKEFUN_INPUT_DIR');f=os.listdir(d)[0]
open(g('MAKEFUN_OUTPUT_DIR')+'/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(d+'/'+f).read())))))
