import json,urllib.request,urllib.parse,time,sys,os,math
loc=json.load(open('loc.json'))
Q=dict(anitkabir='Anıtkabir Mozole',atakule='Atakule',kocatepe_mosque='Kocatepe Camii',tbmm='Türkiye Büyük Millet Meclisi',presidential_complex='Cumhurbaşkanlığı Külliyesi',hagia_sophia='Ayasofya',blue_mosque='Sultanahmet Camii',suleymaniye_mosque='Süleymaniye Camii',camlica_mosque='Büyük Çamlıca Camii',ortakoy_mosque='Ortaköy Camii',galata_tower='Galata Kulesi',maidens_tower='Kız Kulesi',dolmabahce_palace='Dolmabahçe Sarayı',camlica_tower='Çamlıca Kulesi',istanbul_sapphire='Sapphire',haydarpasa_station='Haydarpaşa Garı',rumeli_fortress='Rumeli Hisarı',valens_aqueduct='Bozdoğan Kemeri',istanbul_airport_tower='İstanbul Havalimanı kontrol kulesi',selimiye_mosque='Selimiye Camii',bursa_ulu_cami='Ulu Cami',canakkale_martyrs_memorial='Çanakkale Şehitleri Anıtı',library_of_celsus='Celsus Kütüphanesi',izmir_clock_tower='Saat Kulesi',aspendos_theatre='Aspendos Tiyatrosu',hadrians_gate='Hadrian Kapısı',alanya_red_tower='Kızıl Kule',mevlana_museum='Mevlana Müzesi',cifte_minareli_medrese='Çifte Minareli Medrese',ishak_pasha_palace='İshak Paşa Sarayı',eiffel_tower='Tour Eiffel',arc_de_triomphe='Arc de Triomphe',elizabeth_tower_big_ben='Elizabeth Tower',colosseum='Colosseo',leaning_tower_of_pisa='Torre di Pisa',brandenburg_gate='Brandenburger Tor',parthenon='Parthenon',saint_basils_cathedral="Saint Basil's Cathedral",berlin_tv_tower='Berliner Fernsehturm',pyramids_of_giza='Great Pyramid of Giza',burj_khalifa='Burj Khalifa',burj_al_arab='Burj Al Arab',taj_mahal='Taj Mahal',petronas_towers='Petronas Twin Towers',taipei_101='Taipei 101',marina_bay_sands='Marina Bay Sands',sydney_opera_house='Sydney Opera House',empire_state_building='Empire State Building',us_capitol='United States Capitol',space_needle='Space Needle',cn_tower='CN Tower',tokyo_tower='Tokyo Tower',chichen_itza='El Castillo',gateway_arch='Gateway Arch')
if len(sys.argv)>1: Q=dict(a.split('=',1) for a in sys.argv[1:])
def rect(r):  # min-area rectangle: long side, short side, long-axis azimuth
    la=sum(p[1] for p in r)/len(r); k=math.cos(math.radians(la))*111320; P=[((p[0]-r[0][0])*k,(p[1]-r[0][1])*110574*1.0) for p in r]; best=None
    for (a,b),(c,d) in zip(P,P[1:]):
        L=math.hypot(c-a,d-b)
        if L<.5: continue
        u=((c-a)/L,(d-b)/L); s=[x*u[0]+y*u[1] for x,y in P]; t=[-x*u[1]+y*u[0] for x,y in P]; w,h=max(s)-min(s),max(t)-min(t)
        if best is None or w*h<best[0]:
            cs,ct=(max(s)+min(s))/2,(max(t)+min(t))/2; cx,cy=cs*u[0]-ct*u[1],cs*u[1]+ct*u[0]; az=math.degrees(math.atan2(u[0],u[1]))
            if h>w: az+=90
            best=(w*h,round(max(w,h),1),round(min(w,h),1),round(az%180,1),round(r[0][1]+cy/110574,6),round(r[0][0]+cx/k,6))
    return best[1:]
for n,q in Q.items():
    la,lo=loc[n]; d=.006; f=f'osm/{n}.json'
    if len(sys.argv)>1 or not os.path.exists(f):
        u='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode(dict(q=q,format='jsonv2',polygon_geojson=1,limit=6,bounded=1,viewbox=f'{lo-d},{la+d},{lo+d},{la-d}',dedupe=0))
        try: open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'landmark-placement-check/1.0'}),timeout=30).read())
        except Exception as e: print(n,'ERR',e); continue
        time.sleep(1.1)
    print('#',n)
    for e in json.load(open(f)):
        g=e['geojson']; r=g['coordinates'][0] if g['type']=='Polygon' else max(g['coordinates'],key=lambda c:len(c[0]))[0] if g['type']=='MultiPolygon' else g['coordinates'] if g['type']=='LineString' and len(g['coordinates'])>2 else None
        print('  ',e['osm_type'][0]+str(e['osm_id']),e['category'],e['type'],e['name'][:30],e['lat'][:9],e['lon'][:9],rect(r) if r else '-')
