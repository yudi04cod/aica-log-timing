import re,glob
f,=glob.glob('/input/*')
open(f'/output/{f[7:-3]}.out','w').write(str(sum(map(int,re.findall(rb'took=(\d{1,30})ms',open(f,'rb').read())))))