import json,glob
from PIL import Image,ImageDraw,ImageFont
exec(open('/dev/stdin').read()) if 0 else None
S={'0':'x galata_tower blue_mosque atakule kocatepe_mosque tbmm hagia_sophia presidential_complex camlica_mosque','1':'maidens_tower dolmabahce_palace haydarpasa_station rumeli_fortress ortakoy_mosque camlica_tower istanbul_sapphire suleymaniye_mosque valens_aqueduct','A':'istanbul_airport_tower selimiye_mosque bursa_ulu_cami x library_of_celsus izmir_clock_tower aspendos_theatre hadrians_gate alanya_red_tower','B':'mevlana_museum cifte_minareli_medrese ishak_pasha_palace x arc_de_triomphe elizabeth_tower_big_ben colosseum leaning_tower_of_pisa brandenburg_gate','C':'parthenon saint_basils_cathedral berlin_tv_tower pyramids_of_giza burj_khalifa burj_al_arab taj_mahal petronas_towers taipei_101','D':'marina_bay_sands sydney_opera_house empire_state_building us_capitol space_needle cn_tower tokyo_tower chichen_itza gateway_arch'}
I={}
for k,v in S.items():
    im=Image.open(f'sheet{k}.jpg')
    for i,n in enumerate(v.split()): I[n]=im.crop((760*(i%3),570*(i//3),760*(i%3)+760,570*(i//3)+570))
I.update(eiffel_tower=Image.open('eif.jpg'),canakkale_martyrs_memorial=Image.open('can.jpg'),anitkabir=Image.open('ani.jpg'))
M=json.load(open('manifest.json')); f=ImageFont.truetype(glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)[0],22)
W,h,H=560,420,454; O=Image.new('RGB',(W*6,H*9),(25,30,34)); d=ImageDraw.Draw(O)
for i,m in enumerate(M): x,y=W*(i%6),H*(i//6); O.paste(I[m['id']].resize((W,h),3),(x,y)); d.text((x+10,y+h+3),m['name'],font=f,fill='white')
O.save('preview_all.jpg',quality=88)
