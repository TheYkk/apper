import sys
from PIL import Image
f=sys.argv[1:]; w,h=Image.open(f[0]).size; w=min(w,900); h=int(w*.75); S=Image.new('RGB',(w*2,h*((len(f)+1)//2)))
for i,x in enumerate(f): S.paste(Image.open(x).convert('RGB').resize((w,h)),(i%2*w,i//2*h))
S.save('/tmp/s.png')
