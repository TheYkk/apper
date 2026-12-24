import sys; from PIL import Image
n=sys.argv[2:]; im=Image.new('RGB',(1920,540*((len(n)+1)//2)))
for i,k in enumerate(n): im.paste(Image.open(f'../ren/{k}.jpg').resize((960,540)),(i%2*960,i//2*540))
im.save(sys.argv[1],quality=88)
