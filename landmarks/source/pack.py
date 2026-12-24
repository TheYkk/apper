import json,struct,os,math
from PIL import Image
# name: (title, city/country)
T={'anitkabir':('Anıtkabir','Ankara, Turkey'),'atakule':('Atakule','Ankara, Turkey'),'kocatepe_mosque':('Kocatepe Mosque','Ankara, Turkey'),'tbmm':('Grand National Assembly (TBMM)','Ankara, Turkey'),'presidential_complex':('Presidential Complex','Ankara, Turkey'),
'hagia_sophia':('Hagia Sophia','Istanbul, Turkey'),'blue_mosque':('Blue Mosque','Istanbul, Turkey'),'suleymaniye_mosque':('Süleymaniye Mosque','Istanbul, Turkey'),'camlica_mosque':('Çamlıca Mosque','Istanbul, Turkey'),'ortakoy_mosque':('Ortaköy Mosque','Istanbul, Turkey'),'galata_tower':('Galata Tower','Istanbul, Turkey'),"maidens_tower":("Maiden's Tower",'Istanbul, Turkey'),
'dolmabahce_palace':('Dolmabahçe Palace','Istanbul, Turkey'),'camlica_tower':('Çamlıca Tower','Istanbul, Turkey'),'istanbul_sapphire':('Istanbul Sapphire','Istanbul, Turkey'),'haydarpasa_station':('Haydarpaşa Station','Istanbul, Turkey'),'rumeli_fortress':('Rumeli Fortress','Istanbul, Turkey'),'valens_aqueduct':('Aqueduct of Valens','Istanbul, Turkey'),'istanbul_airport_tower':('Istanbul Airport Control Tower','Istanbul, Turkey'),
'selimiye_mosque':('Selimiye Mosque','Edirne, Turkey'),'bursa_ulu_cami':('Ulu Cami','Bursa, Turkey'),'canakkale_martyrs_memorial':("Çanakkale Martyrs' Memorial",'Çanakkale, Turkey'),'library_of_celsus':('Library of Celsus','Ephesus, Turkey'),'izmir_clock_tower':('İzmir Clock Tower','İzmir, Turkey'),'aspendos_theatre':('Aspendos Theatre','Antalya, Turkey'),"hadrians_gate":("Hadrian's Gate",'Antalya, Turkey'),'alanya_red_tower':('Red Tower','Alanya, Turkey'),'mevlana_museum':('Mevlana Museum','Konya, Turkey'),'cifte_minareli_medrese':('Çifte Minareli Medrese','Erzurum, Turkey'),'ishak_pasha_palace':('Ishak Pasha Palace','Doğubayazıt, Turkey'),
'eiffel_tower':('Eiffel Tower','Paris, France'),'arc_de_triomphe':('Arc de Triomphe','Paris, France'),'elizabeth_tower_big_ben':('Elizabeth Tower (Big Ben)','London, UK'),'colosseum':('Colosseum','Rome, Italy'),'leaning_tower_of_pisa':('Leaning Tower of Pisa','Pisa, Italy'),'brandenburg_gate':('Brandenburg Gate','Berlin, Germany'),'parthenon':('Parthenon','Athens, Greece'),"saint_basils_cathedral":("Saint Basil's Cathedral",'Moscow, Russia'),'berlin_tv_tower':('Berlin TV Tower','Berlin, Germany'),'pyramids_of_giza':('Pyramids of Giza','Giza, Egypt'),'burj_khalifa':('Burj Khalifa','Dubai, UAE'),'burj_al_arab':('Burj Al Arab','Dubai, UAE'),'taj_mahal':('Taj Mahal','Agra, India'),'petronas_towers':('Petronas Towers','Kuala Lumpur, Malaysia'),'taipei_101':('Taipei 101','Taipei, Taiwan'),'marina_bay_sands':('Marina Bay Sands','Singapore'),'sydney_opera_house':('Sydney Opera House','Sydney, Australia'),'empire_state_building':('Empire State Building','New York, USA'),'us_capitol':('US Capitol','Washington DC, USA'),'space_needle':('Space Needle','Seattle, USA'),'cn_tower':('CN Tower','Toronto, Canada'),'tokyo_tower':('Tokyo Tower','Tokyo, Japan'),'chichen_itza':('Chichen Itza (El Castillo)','Yucatán, Mexico'),'gateway_arch':('Gateway Arch','St. Louis, USA')}
names=open('names.txt').read().split(); loc=json.load(open('place.json')); assert set(names)==set(T),set(names)^set(T)
M=[]
for n in names:
    e=dict(id=n,name=T[n][0],place=T[n][1],**loc[n])
    for l,s in enumerate(('','_lod1','_lod2')):
        p=f'baked/{n}/{n}{s}.glb'; f=open(p,'rb'); f.read(12); k,_=struct.unpack('<II',f.read(8)); g=json.loads(f.read(k))
        pr=[q for m in g['meshes'] for q in m['primitives']]; tr=sum(g['accessors'][q['indices']]['count'] for q in pr)//3
        for im in g['images']: assert os.path.exists(f'baked/{n}/'+im['uri']),im
        if l==0:
            A=[g['accessors'][q['attributes']['POSITION']] for q in pr]; lo=[min(a['min'][i] for a in A) for i in range(3)]; hi=[max(a['max'][i] for a in A) for i in range(3)]
            e.update(height_m=round(hi[1],1),footprint_m=[round(hi[0]-lo[0],1),round(hi[2]-lo[2],1)],foundation_below_ground_m=round(-lo[1],1))
        w=Image.open(f'baked/{n}/'+g['images'][0]['uri']).size; e.setdefault('lods',[]).append(dict(file=f'{n}/{n}{s}.glb',triangles=tr,texture=w[0]))
    M.append(e)
json.dump(M,open('manifest.json','w'),ensure_ascii=False,indent=1); print(len(M),sum(e['lods'][0]['triangles'] for e in M)//54,max(e['lods'][0]['triangles'] for e in M),max(e['lods'][2]['triangles'] for e in M))
