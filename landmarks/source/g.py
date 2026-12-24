import urllib.request,urllib.parse,json,time,math
src=open('/home/user/lm/osmget.py').read(); exec(src[src.index('def rect'):src.index('for n,q in Q.items')])
def g(path,**k):
    time.sleep(1.1); return json.load(urllib.request.urlopen(urllib.request.Request('https://nominatim.openstreetmap.org/'+path+'?'+urllib.parse.urlencode(dict(format='jsonv2',polygon_geojson=1,**k)),headers={'User-Agent':'landmark-placement-check/1.0'}),timeout=30))
def show(t,e):
    q=e['geojson']; r=q['coordinates'][0] if q['type']=='Polygon' else q['coordinates'][0][0] if q['type']=='MultiPolygon' else None
    print(t,'|',e['osm_type'][0]+str(e['osm_id']),e['category'],e['type'],e['name'][:40],e['lat'][:9],e['lon'][:10],rect(r) if r else q['type'])
