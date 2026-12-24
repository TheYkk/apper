import sys; from PIL import Image
pre=sys.argv[1]
for k in range(3):
    S=Image.new('RGB',(1600,1000))
    for j in range(4):
        i=k*4+j+1
        if i<11: S.paste(Image.open(f'/tmp/{pre}_{i:02d}.jpg'),(j%2*800,j//2*500))
    S.crop((0,0,1600,1000 if k<2 else 500)).save(f'/tmp/{pre}s{k}.jpg')
