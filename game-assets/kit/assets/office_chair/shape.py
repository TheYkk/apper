"""shape of the tufted cushions, shared by the model and the texture"""
import math
SW,SD,ST=.520,.500,.098; SZ=.452; SY0=-.265          # seat: width, depth, thickness, underside height, front edge
BW,BH,BT=.500,.500,.090; BZ=.585                     # back
def grid(nx,ny,x0,dx,y0,dy):
    o=[]
    for j in range(ny):
        for i in range(nx+(j%2==0)): o.append((x0+(i-(nx-(j%2))/2+(0 if j%2 else 0))*dx if 0 else (i-(nx+(j%2==0)-1)/2)*dx+x0,y0+j*dy))
    return o
SB=grid(3,4,0,.118,SY0+.110,.088)                     # seat buttons (x,y)
BB=grid(3,5,0,.112,.075,.082)                         # back buttons (x,height above BZ)
def tuft(x,y,B,r=.034,crease=.030,dx=.118,dy=.088):
    d=0
    for a,b in B: q=((x-a)**2+(y-b)**2)/r**2; d=max(d,math.exp(-q*1.6))
    return d
def seat(v,u):
    """v 0..1 front to back, u angle -> x, y, z"""
    e=(1-abs(2*v-1)**7)**(1/2.6) if 0<v<1 else 0; hw=SW/2*(.85+.15*e)*(1-.05*v); y=SY0+SD*v; c,s=math.cos(u),math.sin(u); x=hw*math.copysign(abs(c)**.42,c); t=ST*(.42+.58*e)
    k=max(0,1-(abs(x)/hw)**4); top=SZ+t*(.60+.40*k)*(abs(s)**.36); droop=-.030*max(0,1-v/.22)**2
    if s>=0: z=top-.0135*tuft(x,y,SB)*k**.5*e+droop-.010*math.exp(-((x/.17)**2+((v-.55)/.28)**2))
    else: z=SZ-.004*abs(s)**.5+droop*.8
    return x,y,z
def spine(v): return .232+.085*v-.036*math.sin(math.pi*min(1,v*1.15))+.03*max(0,v-.75)
def back(v,u):
    e=(1-abs(2*v-1)**7)**(1/2.6) if 0<v<1 else 0; hw=BW/2*(.84+.16*e)*(1-.10*v*v); h=BH*v; c,s=math.cos(u),math.sin(u); x=hw*math.copysign(abs(c)**.42,c); t=BT*(.40+.60*e); k=max(0,1-(abs(x)/hw)**4); wing=-.030*(abs(x)/hw)**2.2
    if s>=0: y=spine(v)-t*(.62+.38*k)*abs(s)**.36+.0135*tuft(x,h,BB)*k**.5*e+wing
    else: y=spine(v)+.006*abs(s)**.5+wing
    return x,y,BZ+h
