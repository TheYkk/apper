import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'../home_common'))
from homewear import *
t=start('DesktopComputer',211,{'monitor':2.0,'input':1.9,'case':1.8}); setn=t.setn; M=t.mat; Pt=t.part; prep(t); X,Y,Z=t.P.T; rg=np.random.default_rng(8)
F=-.140; CB=.262; ZB=.012; ZT=.130; MF=-.128; MZ0=.176; MC=MZ0+.165; SC=MC+.016; YB=MF+.301; INKG='#3b3a3c'; TEAL='#1f7f86'
# ======================================================================= 1 base
metals(t,galv=((.56,.58,.59),.40,.10,(.44,.46,.48)),galv_rust=((.50,.50,.49),.46,.14,(.34,.24,.16)),badge=((.66,.66,.66),.26,.04,None),disc=((.80,.80,.82),.10,.02,None))
plastics(t,dict(putty=('#cfc8b6',.46,0),putty_drive=('#c3bba6',.44,0),putty_metal=('#cbc4b2',.42,0),button_grey=('#a9a598',.38,2e-5),dark_plastic=('#4b4a4b',.46,4e-5),black_plastic=('#19191b',.42,4e-5),black=('#070707',.9),rubber=('#1a1918',.8,6e-5),accent_teal=(TEAL,.36,2e-5),mask_grey=('#6f6c66',.48,4e-5),crt=('#0b0d0e',.05,0),
    led_green=('#0d4a1c',.14,0),led_amber=('#5a3206',.14,0),led_off=('#2a3526',.16,0),display=('#160605',.08,0),disc_clear=('#d9dde0',.10,0),floppy_black=('#1d1d20',.44,3e-5),floppy_blue=('#24508f',.42,3e-5),floppy_grey=('#8e8d88',.44,3e-5),label=('#efe9da',.75,0),port_blue=('#2b4d9b',.45,2e-5),port_pink=('#b0476e',.45,2e-5),port_violet=('#6a4d95',.45,2e-5),port_green=('#3f8f5a',.45,2e-5),
    mark_red=('#b3241c',.35,2e-5),cord_grey=('#a39d8f',.52,4e-5),cord_black=('#18181a',.5,4e-5),note_yellow=('#f1d95a',.86,0),note_pink=('#ef8fa9',.86,0),duck_yellow=('#f3bd1c',.30,1e-5),duck_orange=('#e0641a',.32,1e-5),duck_eye=('#0c0c0e',.08,0),key_light=('#d8d2c1',.42,3e-5),key_dark=('#a29d90',.42,3e-5),kb_dark=('#3c3b3a',.7,5e-5),pad=('#24272e',.92,0),pencil=('#e0a21c',.28,1e-5),pencil_tip=('#d8b487',.7,2e-5),eraser=('#cf6f72',.8,4e-5)))
ab=M('putty','putty_drive','mask_grey','button_grey'); abs_grain(t,ab,6e-5,560); q,i_=t.cells(900,20); t.H-=M('putty')*(1-ss(.18,.36,q))*3e-5; pm=M('putty_metal'); t.H+=pm*(t.noise(420,2,23)-.5)*6e-5; brush(t,M('galv','galv_rust'),0,.4); q,i_=t.cells(26,24); g_=M('galv','galv_rust'); t.R+=g_*(i_-.5)*.16; t.C*=(1+g_*(i_-.5)*.16)[:,None]
screws(t,'(back_scr|back_slotscr)',.0020,.0005,'cross'); be=M('putty','putty_drive','putty_metal','key_light','key_dark','button_grey')
yellowing(t,be,.60,(.60,.46,.25)); yellowing(t,M('cord_grey','key_light'),.35,seed=5)
def NM(rx): p=pids(t,rx)[0]; return tuple(t.pc[p])
if setn=='monitor':
    # ---- the desktop on the tube: 640 x 480
    import random
    im=Image.new('RGB',(1280,960),'#2b6f78'); d=ImageDraw.Draw(im); P2=lambda s:font(f2('PressStart2P'),s); V=lambda s:font(f2('VT323'),s)
    for y in range(0,960,16):
        for x in range((y//16%2)*16,1280,32): d.rectangle([x,y,x+3,y+3],fill='#35808a')
    def win(x,y,w,h,title,act=True,bg='#ffffff'):
        d.rectangle([x+8,y+8,x+w+8,y+h+8],fill='#163c42'); d.rectangle([x,y,x+w,y+h],fill='#c6c3bb',outline='#101010',width=3); d.line([(x+4,y+h-4),(x+4,y+4),(x+w-4,y+4)],fill='#ffffff',width=4); d.line([(x+w-4,y+6),(x+w-4,y+h-4),(x+6,y+h-4)],fill='#7d7a72',width=4)
        d.rectangle([x+10,y+10,x+w-10,y+46],fill='#1d3f8c' if act else '#8a877f'); d.text((x+52,y+18),title,font=P2(20),fill='#ffffff'); d.rectangle([x+14,y+14,x+42,y+42],fill='#c6c3bb',outline='#101010',width=2); d.rectangle([x+20,y+26,x+36,y+31],fill='#101010')
        for k in(0,1): X0=x+w-78+k*34; d.rectangle([X0,y+14,X0+28,y+42],fill='#c6c3bb',outline='#101010',width=2); d.polygon([(X0+7,y+(24 if k==0 else 33)),(X0+21,y+(24 if k==0 else 33)),(X0+14,y+(34 if k==0 else 23))],fill='#101010')
        d.rectangle([x+10,y+82,x+w-10,y+h-10],fill=bg,outline='#101010',width=2)
    win(40,40,620,430,'File Cabinet',False); [d.text((64+i*110,54+40),q,font=P2(15),fill='#101010') for i,q in enumerate(('File','Edit','View','Help'))]
    for i,(q,c) in enumerate((('REPORTS','#e6b93a'),('TAXES 92','#e6b93a'),('GAMES','#e6b93a'),('DUCKS','#e6b93a'),('README','#ffffff'),('BUDGET','#ffffff'),('MEMO_7','#ffffff'),('TRASH','#c6c3bb'))):
        x=84+(i%4)*140; y=150+(i//4)*140; d.rectangle([x,y+(12 if i<4 else 0),x+(76 if i<4 else 56),y+66],fill=c,outline='#101010',width=3); i<4 and d.rectangle([x,y,x+32,y+14],fill=c,outline='#101010',width=3); i>=4 and [d.line([(x+10,y+14+k*11),(x+46,y+14+k*11)],fill='#6b6b6b',width=3) for k in range(5)]; d.text((x+36,y+86),q,font=P2(13),fill='#101010',anchor='mm')
    win(470,250,760,560,'QUARTERLY.TXT'); [d.text((494+i*110,304),q,font=P2(15),fill='#101010') for i,q in enumerate(('File','Edit','Find','Help'))]
    for i,q in enumerate(('Memo: Q3 figures','','Dear all,','Sales of rubber ducks are UP','by 340 percent. We do not know','why. Please stop asking the','duck on my monitor.','','Yours, R. Alder','Dept. of Small Floaty Things_')): d.text((500,346+i*44),q,font=V(46),fill='#101010')
    d.rectangle([1192,332,1220,800],fill='#dedbd3',outline='#101010',width=2); d.rectangle([1194,380,1218,440],fill='#c6c3bb',outline='#101010',width=2)
    win(90,560,330,300,'Paint',False); d.ellipse([170,720,320,820],fill='#f2c21c',outline='#101010',width=4); d.ellipse([250,660,330,740],fill='#f2c21c',outline='#101010',width=4); d.polygon([(326,690),(362,702),(326,714)],fill='#e0641a',outline='#101010'); d.ellipse([292,684,304,696],fill='#101010'); d.arc([190,740,270,800],20,170,fill='#101010',width=4); d.line([(120,826),(390,826)],fill='#2f6fd0',width=8)
    d.rectangle([0,908,1280,960],fill='#c6c3bb'); d.line([(0,908),(1280,908)],fill='#ffffff',width=4); d.rectangle([10,916,190,952],fill='#c6c3bb',outline='#101010',width=3); d.text((26,926),'LODESTAR',font=P2(18),fill='#1d3f8c'); d.text((1262,926),'4:47 PM',font=P2(18),fill='#101010',anchor='ra'); d.text((220,926),'Memory 7.2 MB free',font=P2(16),fill='#4a4a4a')
    d.polygon([(896,640),(896,692),(908,680),(918,702),(928,697),(918,676),(934,676)],fill='#ffffff',outline='#101010')
    g=srgb2lin(np.asarray(im.filter(ImageFilter.GaussianBlur(1.0)),f32)/255); bl=srgb2lin(np.asarray(im.resize((320,240)).filter(ImageFilter.GaussianBlur(9)).resize(im.size,Image.BILINEAR),f32)/255); g=g*.90+bl*.16; yy,xx=np.mgrid[0:960,0:1280].astype(f32); g*=(.80+.20*np.cos(yy*2*np.pi/4))[...,None]; g*=np.clip(1.10-.62*((xx/1280-.5)**2+(yy/960-.5)**2)*1.7,0,1)[...,None]; g[...,2]*=1.05
    im=Image.fromarray((lin2srgb(np.clip(g*.86,0,1))*255).astype(np.uint8)).convert('RGBA'); D(t,'mon_crt',im,(0,MF+.018,SC),.268,.201,depth=.05,cosmin=.2,rough=.06,emis=.80,name='screen'); mk=M('mask_grey'); t.Em+=t.C*np.array((.42,.62,.66),f32)*(mk*.14*ss(MF+.000,MF+.022,Y))[:,None]
    a=img(60,12.5,ppm=30); a.poly([(6,2.4),(7.3,5.2),(10.2,6.2),(7.3,7.4),(6,10.2),(4.7,7.4),(1.8,6.2),(4.7,5.2)],TEAL); fit(a,14,6.4,'ORRERY',7.4,'#1c2430',AUD,43); D(t,'mon_badge',a,(-.118,MF-.0004,MZ0+.0240),.060,.0125,rough=.4,metal=.3,height=-1e-4,wear=.05,name='badge_engraving')
    def sun(a,x,y,r,full): a.circ(x,y,r,None if not full else INKG,INKG,.35); [a.line([(x+r*1.5*C_(k*.785),y+r*1.5*S_(k*.785)),(x+r*2.1*C_(k*.785),y+r*2.1*S_(k*.785))],INKG,.35) for k in range(8)]
    a=img(100,9,ppm=30); sun(a,12,4.5,1.5,1); a.circ(33.5,4.5,2.4,None,INKG,.4); a.d.pieslice([31.1*30,2.1*30,35.9*30,6.9*30],90,270,fill=INKG); a.line([(51,4.5),(59,4.5)],INKG,.45); a.poly([(51,3),(51,6),(49,4.5)],INKG); a.poly([(59,3),(59,6),(61,4.5)],INKG); a.line([(76.5,1.4),(76.5,7.6)],INKG,.45); a.poly([(75,2),(78,2),(76.5,.4)],INKG); a.poly([(75,7),(78,7),(76.5,8.6)],INKG); D(t,'mon_bezel',a,(.018+.038,MF,MZ0+.0118),.100,rough=.5,height=-2e-5,wear=.08,name='pictogram')
    a=img(24,7,ppm=30); a.text(12,3.5,'POWER',3.8,INKG); D(t,'mon_bezel',a,(.144,MF,MZ0+.0128),.024,rough=.5,height=-2e-5,wear=.10); a=img(60,9,ppm=28); a.text(30,4.5,'VISTA 14c   .28 dot',4.4,INKG,MED); D(t,'mon_bezel',a,(-.130,MF,MZ0+.3110) if 0 else (.112,MF,MZ0+.3125),.060,rough=.5,height=-2e-5,wear=.10)
    a=img(24,24,'#1f7f86',26); a.rect(1,1,22,22,None,'#f2ecdc',.8,r=2); a.text(12,8,'LOW',5.6,'#f2ecdc'); a.text(12,14,'RADIATION',3.6,'#f2ecdc'); a.text(12,19,'92',4,'#f2c21c'); D(t,'mon_bezel',a,(.163,MF,MC+.118) if 0 else (-.1665,MF,MZ0+.062),.022,rough=.32,height=8e-5,wear=.2,rot=4,name='labels')
    LY=YB-.0; D(t,'mon_label',plate_art(100,55,'ORRERY DISPLAY WORKS',(('MODEL','VISTA 14c'),('SERIAL','V14-92-006318'),('INPUT','100-240 V~ 1.6 A'),('SCAN','31-50 kHz')),bg='#e9e4d6'),(0,MF+.0330+.2690,MC+.036),.100,.055,n=BK,rough=.45,wear=.08,name='labels')
    a=img(96,14,ppm=20); a.warn(8,7,6,kind='bolt'); a.text(16,4.4,'HIGH VOLTAGE INSIDE',5,INKG,anchor='lm'); a.text(16,10.4,'No user serviceable parts',4.2,INKG,MED,'lm'); D(t,'mon_shell',a,(0,MF+.0330+.2680,MC+.080) if 0 else (.0,MF+.0330+.2680,MC-.012+.012+.0),.090,n=BK,rough=.45,depth=.02,wear=.1) if 0 else None
    a=img(58,52,'#f1d95a',22); a.rect(0,0,58,7,(205,175,45,90)); [a.text(29,14+i*10.4,q,8.2,c,PEN) for i,(q,c) in enumerate((('password is','#1b2f7a'),('quack123','#b01818'),('DO NOT TELL','#1b2f7a'),('ANYONE','#1b2f7a')))]; c=NM('note_a'); D(t,'note_a',a,c,.058,.052,depth=.03,cosmin=.1,rough=.86,name='note')
    a=img(44,51,'#ef8fa9',22); a.rect(0,0,44,6,(200,90,120,80)); [a.text(22,14+i*10,q,8.4,'#2a2350',PEN) for i,q in enumerate(('call Mum','feed duck','back up!!'))]; c=NM('note_b'); D(t,'note_b',a,c,.044,.051,depth=.03,cosmin=.1,rough=.86,name='note'); paperfibre(t,M('note_yellow','note_pink'))
    t.Em[Pt('mon_led')&(t.N[:,1]<-.2)]=(.10,1.,.16)
    sp=Pt('duck_(body|head|wings)'); t.lay(sp*ss(.5,.8,t.crev+.3*t.dn)*.5,(.55,.25,.02),.4,name='duck_shade')
if setn=='input':
    import json; J=json.load(open(HERE+'/keys.json')); tl=math.radians(J['TILT']); KN=(0,-math.sin(tl),math.cos(tl)); KU=(0,math.cos(tl),math.sin(tl)); KP=lambda x,y,z:(J['KX']+x,J['KY']+y*math.cos(tl)-z*math.sin(tl),.0128+y*math.sin(tl)+z*math.cos(tl))
    a=img(452,166,ppm=20); K2='#2b2a2c'
    def arrow(x,y,dx,dy): px_,py_=-dy,dx; a.line([(x-dx*2.4,y-dy*2.4),(x+dx*.8,y+dy*.8)],K2,.7); a.poly([(x+dx*3,y+dy*3),(x+dx*.6+px_*1.7,y+dy*.6+py_*1.7),(x+dx*.6-px_*1.7,y+dy*.6-py_*1.7)],K2)
    for cx,cy,w,q,h,r in J['keys']:
        x=(cx+.226)*1000; y=(.083-cy)*1000; L=x-w*18.5/2+4.6; T_=y-4.3 if h==1 else y-13
        if q in '\u2191\u2193\u2190\u2192' and q: dx,dy={'\u2191':(0,-1),'\u2193':(0,1),'\u2190':(-1,0),'\u2192':(1,0)}[q]; arrow(x,y-.4,dx,dy)
        elif q=='': pass
        elif ' ' in q and len(q)<=3: u,v=q.split(' '); a.text(L+.8,T_+1.2,u,3.5,K2); a.text(L+.8,T_+7,v,3.5,K2)
        elif len(q)==1: a.text(L+1.2,T_+1.8,q,4.3,K2)
        elif q[0]=='F' and len(q)<=3: a.text(L,y-1,q,3.2,K2,anchor='lm')
        else: fit(a,L-1.2,T_+1.4,q,2.7,K2,w=w*18.5-6.4)
        if q in('F','J'): a.rect(x-2,y+3.4,4,.7,K2)
    [a.text((x+.226)*1000,(.083-.0525)*1000-10,q,2.8,'#3b3a3c') for x,q in((.150,'NUM'),(.168,'CAPS'),(.186,'SCROLL'))]
    D(t,'(key_|kb_body)',a,KP(0,0,.024),.452,.166,n=KN,up=KU,depth=.014,cosmin=.85,rough=.44,wear=.10,name='key_print'); q=img(46,10,ppm=30); q.poly([(5,1.6),(6,4),(8.4,5),(6,6),(5,8.4),(4,6),(1.6,5),(4,4)],TEAL); fit(q,11,5.1,'ORRERY',5.6,'#1c2430',AUD,32); D(t,'kb_logo',q,KP(.185,.0715,.022),.046,.010,n=KN,up=KU,rough=.4,metal=.3,height=-8e-5,wear=.06,name='badge_engraving')
    t.Em[Pt('kb_led_0')&(t.N[:,2]>.2)]=(.10,1.,.16)
    # concave key tops, worn shine on the busy ones
    ks=M('key_light','key_dark'); lx=(X-J['KX']); topk=ks*(t.N@np.array(KN,f32)>.93); ly=(Y-J['KY'])*math.cos(tl)+(Z-.0128)*math.sin(tl)
    for cx,cy,w,q,h,r in J['keys']:
        i=topk&(np.abs(lx-cx)<w*.0185/2-.001)&(np.abs(ly-cy)<.0085*h); j=np.flatnonzero(i)
        if not len(j): continue
        u=(lx[j]-cx)/.0062 if w<3 else 0*j; v=(ly[j]-cy)/.0062; wv=dict(E=1,T=.9,A=1,S=.95,N=.8,O=.9,I=.8,R=.7,W=.8,D=.7,L=.6).get(q,.35 if len(q)==1 else .15)
        if q in('','Enter','Shift','Backspace'): wv=1.
        k=np.exp(-(np.square(u)*(1 if w<3 else 0)+v*v)*.7)*wv; t.R[j]+=(.17-t.R[j])*k*.75; t.H[j]-=k*3e-5; t.C[j]*=(1+.10*k)[:,None]
    # mouse pad: ocean print with fabric weave
    pa=math.radians(-4); a=grad(215,180,[(0,'#f2a65a'),(.38,'#e2607a'),(.56,'#6a3f8e'),(.6,'#1d3557'),(1,'#0f2038')],14)
    a.circ(108,92,30,'#ffd87a'); [a.rect(70,y_,76,h_,'#c9527c') for y_,h_ in((96,2),(101,2.6))]; a.poly([(0,108),(215,108),(215,180),(0,180)],'#183a5c'); [a.line([(108-l+rg.uniform(-9,9),112+i*4.6),(108+l+rg.uniform(-9,9),112+i*4.6)],'#ffc56b' if i<9 else '#4a86a8',1.1) for i,l in enumerate(np.linspace(34,10,14))]
    for s_,bx in((-1,26),(1,190)): 
        a.line([(bx,170),(bx-s_*4,130),(bx-s_*9,78)],'#0c1626',4); [a.poly([(bx-s_*9,78),(bx-s_*9+30*C_(q),78+22*S_(q)-8),(bx-s_*9+40*C_(q),78+34*S_(q)+4),(bx-s_*9+24*C_(q),78+20*S_(q))],'#0c1626') for q in np.linspace(math.pi*.95,math.pi*2.05,7)]
    outline(a,107,24,'DUCKFEST 91',15,'#fff3d6',f2('RacingSansOne'),'#5a2a60',1.1); a.text(107,168,'Annual Sales Conference',7,'#d6e6ee'); D(t,'pad_mat',a,(.318,-.300,.0034),.215,.180,n=(0,0,1),up=(-math.sin(pa),math.cos(pa),0),rough=.9,wear=.05,name='pad_print')
    pdm=Pt('pad_mat'); wv=np.sin(X*2*np.pi/.0011)*np.sin(Y*2*np.pi/.0011); t.H+=pdm*wv*6e-5; t.C*=(1+pdm*wv*.10)[:,None]; edge=pdm*(t.up<.5); t.lay(edge,(.02,.02,.022),.85); z_=t.near((.322,-.305,.0034),.085)*pdm; t.lay(z_*ss(.35,.7,t.noise(16,4,25))*.45,t.C*.45+.02,.62,name='pad_shine')
    a=img(108,8,ppm=22); a.text(54,4,'ALDER & SONS  2B  No. 407',4.4,'#7a1512'); D(t,'pencil_wood',a,KP(-.085,.0735,.0277),.075,n=KN,up=KU,depth=.006,cosmin=.3,rough=.3,metal=.2,wear=.1); tp=Pt('pencil_tip'); t.lay(tp*ss(KP(-.181,0,0)[0]+.0005,KP(-.181,0,0)[0]-.0005,-X if 0 else X)*0+tp*(X<J['KX']-.1815),(.03,.03,.035),.35,.2,name='graphite')
    for n_,q,c1,ang,p_ in(('floppy_a',('GAMES','disk 1 of 14'),'#c9352b',14,(-.330,-.330)),('floppy_b',('TAXES','do not lose!!'),'#1f7f86',-9,(-.326,-.322))):
        a=img(71,52,'#efe9da',18); a.rect(0,0,71,9,c1); [a.line([(4,18+i*8),(67,18+i*8)],'#9fb0c4',.35) for i in range(5)]; a.text(35,17,q[0],15,'#1b2f7a',PEN); a.text(35,33,q[1],12,'#1b2f7a',PEN); r=math.radians(ang); o=-.01775; D(t,n_+'_label',a,(p_[0]-o*math.sin(r),p_[1]+o*math.cos(r),.004 if n_[-1]=='a' else .0075),.071,.0525,n=(0,0,1),up=(-math.sin(r),math.cos(r),0),rough=.75,name='labels')
if setn=='case':
    a=img(76,17,ppm=30); a.poly([(9,2.4),(11,7),(15.4,8.5),(11,10),(9,14.6),(7,10),(2.6,8.5),(7,7)],TEAL); fit(a,19,6.6,'ORRERY',7.6,'#1c2430',AUD,40); fit(a,19,13.4,'486 PERSONAL COMPUTER',3.4,'#1c2430',w=40); a.rect(62,2.6,11.6,11.8,TEAL,r=1.4); a.text(67.8,6.4,'66',6,'#fff'); a.text(67.8,11.8,'MHz',3.4,'#fff'); D(t,'front_badge',a,(-.152,F-.0008,.1000),.076,.017,rough=.4,metal=.3,height=-1e-4,wear=.05,name='badge_engraving')
    a=img(30.5,15.5,'#160605',30); S7={'6':'acdefg','.':''}
    def seg(x,y,ch,s,on='#ff2a14',off='#3a0d08'):
        G={'a':(0,0,1,0),'b':(1,0,1,1),'c':(1,1,1,2),'d':(0,2,1,2),'e':(0,1,0,2),'f':(0,0,0,1),'g':(0,1,1,1)}
        for k,(x0,y0,x1,y1) in G.items(): a.line([(x+x0*s+(.35 if x0!=x1 else 0),y+y0*s+(.35 if y0!=y1 else 0)),(x+x1*s-(.35 if x0!=x1 else 0),y+y1*s-(.35 if y0!=y1 else 0))],on if k in ch else off,1.1)
    seg(7.5,3,'acdefg',4.7); seg(17.5,3,'acdefg',4.7); D(t,'speed_window',a,(.0160,F-.0004,.1000),.0300,.0150,rough=.08,emis=1.,name='display_digits')
    def lab(q,x,z,w=16,s=2.6): a=img(w,4.4,ppm=34); fit(a,w/2,2.2,q,s,INKG,w=w,anchor='mm'); D(t,'front_bezel',a,(x,F,z),w/1000,rough=.5,height=-1.5e-5,wear=.08,name='print')
    for q,x,z in(('POWER',-.055,.0272),('RESET',-.029,.0552),('TURBO',-.029,.0278),('LOCK',-.056,.1118),('PWR',-.0245,.1035),('HDD',-.0245,.0965)): lab(q,x,z,12 if q in('PWR','HDD') else 16)
    a=img(148,8,ppm=26); a.text(12,4,'PHONES',2.4,INKG); a.text(30,4,'VOL',2.4,INKG); a.text(52,4,'BUSY',2.4,INKG); a.text(134,4,'EJECT',2.4,INKG); a.text(92,4,'COMPACT DATA  2x',3.0,INKG,AUD); D(t,'cd_face',a,(.126,F-.0014,.0735+.0125),.148,rough=.45,height=-1.5e-5,name='print'); a=img(60,6,ppm=26); a.text(30,3,'1.44 MB',3,INKG); D(t,'fd_face',a,(.108,F-.0014,.0270+.0255),.05,rough=.45,height=-1.5e-5,name='print')
    a=img(30,38,'#f2c21c',22); a.rect(1,1,28,36,None,'#101010',.7,r=1.5); a.text(15,9,'QUACK',7.4,'#101010',f2('Bangers')); a.text(15,17,'INSIDE',6.6,'#b01818',f2('Bangers')); a.d.ellipse([7*22,22*22,20*22,32*22],fill='#ffffff',outline='#101010',width=9); a.circ(20,22.5,3.6,'#ffffff','#101010',.4); a.poly([(23,22),(27,23.4),(23,24.6)],'#e0641a'); D(t,'front_bezel',a,(.0265,F,.0600) if 0 else (-.0745,F,.1000) if 0 else (.0335,F,.0600),.0165,rough=.32,height=8e-5,wear=.14,rot=-3,name='labels') if 0 else None
    # disc art, floppy label, back of the case
    a=img(120,120,ppm=20); a.circ(60,60,59.5,'#c9352b'); a.d.pieslice([10,10,2390,2390],200,340,fill='#f2c21c'); a.circ(60,60,46.5,None,'#fff3d6',.6); outline(a,60,26,'DUCK QUEST',13,'#fff3d6',f2('Bangers'),'#5e0c0a',.9); a.text(60,40,'II : THE POND AWAKENS',5,'#5e0c0a'); a.text(60,88,'Multimedia PC edition',6,'#fff3d6'); a.text(60,98,'256 colours   (c) 1993 Puddle Soft',4.4,'#fff3d6',MED)
    m=np.asarray(a.im).copy(); yy,xx=np.mgrid[0:2400,0:2400]; r_=np.hypot(xx-1200,yy-1200)/20; m[...,3]=np.where((r_<58.5)&(r_>23),m[...,3],0); cd=NM('disc_cd'); D(t,'disc_cd',Image.fromarray(m),(cd[0],cd[1],cd[2]),.120,.120,n=(0,0,1),up=(.35,1,0),rough=.28,metal=.15,wear=.04,name='disc_print')
    dm=Pt('disc_cd'); an=np.arctan2(Y-cd[1],X-cd[0]); rr=np.hypot(X-cd[0],Y-cd[1]); bare=dm*((rr<.023)|(t.dn>.5)); hue=(an*2/np.pi+rr*60)%1; t.lay(bare*.35,np.stack([.5+.5*np.cos(2*np.pi*(hue+k/3)) for k in range(3)],1),.10,.9,name='disc_rainbow')
    a=img(71,52,'#efe9da',18); a.rect(0,0,71,9,'#c9352b'); a.text(35,24,'BACKUP',15,'#1b2f7a',PEN); D(t,'floppy_in_label',a,NM('floppy_in_label'),.071,.0525,n=(0,0,1),up=(0,1,0),rough=.75,name='labels')
    D(t,'back_plate',plate_art(70,36,'ORRERY SYSTEMS',(('MODEL','486/66'),('SERIAL','OR4-93-10277'),('INPUT','115/230 V~ 5 A')),bg='#e9e4d6',ppm=20),(.012,CB-.0050,ZB+.0945),.070,.036,n=BK,rough=.45,wear=.07,name='labels'); a=img(14,7,ppm=34); a.text(7,3.6,'230',4.4,'#fff'); D(t,'back_volt',a,(.108,CB-.0018,ZB+.024),.012,n=BK,rough=.4)
    a=img(40,18,'#f0c419',22); a.warn(8,9,6.6,kind='bolt'); a.text(16,6,'UNPLUG BEFORE',3.9,'#111',anchor='lm'); a.text(16,12,'OPENING CASE',3.9,'#111',anchor='lm'); D(t,'back_psu',a,(.090,CB-.004,ZT-.0215) if 0 else (.080,CB-.0040,ZT-.0165),.036,n=BK,rough=.4,height=8e-5,wear=.12,name='labels')
    a=img(70,30,'#efe9da',18); a.rect(0,0,70,7,TEAL); a.text(35,3.7,'PROPERTY OF ACCOUNTS',4.6,'#fff'); barcode(a,4,9,62,19,4); D(t,'case_lid',a,(.209,.130,.098),.060,n=(1,0,0),rough=.4,height=8e-5,wear=.16,name='labels'); a=img(60,60,ppm=18); a.circ(30,30,28,'#3f8f5a'); a.text(30,24,'I BRAKE',11,'#fff',f2('Bangers')); a.text(30,38,'for modems',9,'#fff',f2('Bangers')); D(t,'case_lid',a,(-.209,.160,.080),.044,n=(-1,0,0),rough=.36,height=8e-5,wear=.2,rot=9,name='labels')
    for rx,c in(('led_0',(.10,1.,.16)),('led_1',(1.,.45,.04)),('cd_led',(1.,.42,.03)),('fd_led',(.10,1.,.16))): t.Em[Pt(rx)&(t.N[:,1]<-.2)]=c
paperfibre(t,M('label'))
# ======================================================================= 3 wear
n=t.noise(20,5,50); pl=M('putty','putty_drive','putty_metal','button_grey','mask_grey'); t.lay(pl*ss(.80,.95,t.edge*(.55+.8*t.noise(40,4,51)))*.8,t.C*1.22+.05,.34,name='edge_polish'); t.lay(t.scratches(300,2,6,.83)*pl*.40,t.C*1.25+.03,.55,add_h=-2.4e-5,name='scratches'); t.lay(t.scratches(210,7,4,.87)*pl*.42,(.10,.095,.09),.6,name='scuffs')
if pm.any(): t.chips(pm,.34,primer=(.30,.29,.27),metal_c=(.50,.49,.47),rust=.55,flat=-.05)
wear_plastic(t,M('black_plastic','dark_plastic','rubber','accent_teal','key_light','key_dark','cord_black','cord_grey','floppy_black','floppy_blue','floppy_grey','port_blue','port_violet','port_green','pencil','duck_yellow','duck_orange'),.35,.30); wear_metal(t,M('galv','zinc','screw','steel','nickel','badge','brass'),.35,.32,.84); t.lay(M('disc')*t.scratches(420,3,5,.86)*.35,t.C*.8+.1,.35,name='scratches'); rusty(t,M('galv_rust'),.44,.9); rusty(t,M('zinc','screw','steel'),.68,.6)
# ======================================================================= 4 use
HG=(.17,.125,.075)
if setn=='monitor':
    cr=Pt('mon_crt'); rx=np.maximum(np.abs(X)/.138,np.abs(Z-SC)/.104); t.lay(cr*ss(.82,1.02,rx+(n-.5)*.2)*.40,(.22,.19,.15),.6,name='screen_dust'); t.R+=cr*ss(.42,.75,t.noise(14,4,61))*.12; prints(t,'mon_crt',[((rg.uniform(-.12,.12),MF+.018,SC+rg.uniform(-.09,.08)),FR) for _ in range(11)],3,.9,.008)
    bz=Pt('mon_bezel'); d=np.hypot((X-.144)/.03,(Z-MZ0-.024)/.02); t.lay(bz*(1-ss(.6,1.5,d*(.6+.8*n)))*.45,HG,.44,name='hand_grease'); d=np.hypot((X-.05)/.05,(Z-MZ0-.024)/.016); t.lay(bz*(1-ss(.6,1.4,d*(.6+.8*n)))*.35,HG,.44,name='hand_grease')
    vt=Pt('mon_shell')*(np.exp(-((Y-(MF+.203))/.05)**2)); t.lay(vt*ss(.35,.62,n+.3*t.crev)*(t.N[:,2]>-.2)*.42,(.12,.10,.08),.82,name='vent_grime'); ring=np.abs(np.hypot(X+.070,Y+.070)-.036); t.lay(Pt('mon_(bezel|shell)')*(t.up>.7)*(1-ss(.0012,.0034,ring))*ss(.32,.55,t.noise(40,3,66))*.75,(.20,.10,.04),.5,name='coffee_ring')
    prints(t,'mon_bezel',[((s*rg.uniform(.158,.176),MF,MC+rg.uniform(-.12,.12)),FR) for s in(-1,1) for _ in range(5)],5,.8,.008); drip(t,'mon_bezel',0,-.07,.012,MZ0+.329,.030,(.20,.11,.045),.45,31,260,.55,'coffee_drips',FR)
elif setn=='input':
    kb=Pt('kb_body'); ky=M('key_light','key_dark'); t.lay(ky*ss(.50,.80,t.noise(60,4,62)+t.crev*.42)*.50,(.17,.12,.07),.46,name='hand_grease'); t.lay(kb*np.exp(-((ly+.072)/.012)**2)*ss(.3,.65,n)*.45 if 1 else 0,HG,.42,name='hand_grease'); wl=Pt('kb_wells'); q,i2=t.cells(130,64); t.lay(wl*(1-ss(.10,.30,q))*(i2>.45),np.where((i2>.72)[:,None],np.array([.42,.26,.10],f32),np.array([.30,.28,.26],f32)),.9,add_h=5e-4,name='crumbs'); t.lay(wl*ss(.4,.7,n)*.5,(.24,.21,.17),.95,name='lint')
    ms_=Pt('mouse_shell'); d1=t.near((.305,-.285,.030),.022)+t.near((.332,-.280,.030),.022)+t.near((.290,-.32,.018),.025); t.lay(ms_*np.clip(d1,0,1)*ss(.3,.62,n)*.42,HG,.30,name='hand_grease'); t.R-=ms_*np.clip(d1,0,1)*.14; spots(t,M('pad'),60,.86,(.05,.03,.02),.5,.6,1e-5,68,'coffee_drops',.18)
    spots(t,kb|(ky>0),75,.90,(.17,.09,.035),.4,.65,2e-5,69,'coffee_drops',.16)
else:
    fb_=Pt('front_bezel'); d=np.hypot((X+.055)/.026,(Z-.042)/.022); t.lay(fb_*(1-ss(.5,1.4,d*(.6+.8*n)))*.45,HG,.44,name='hand_grease'); t.lay(Pt('(btn_power$|btn_small)')*ss(.45,.7,n+.4*t.crev)*.4,HG,.4,name='hand_grease'); t.lay(Pt('(cdtray_front|cd_face|fd_face)')*ss(.5,.8,n+.5*t.crev)*.35,HG,.46,name='hand_grease')
    bk_=Pt('(back_|port_)')*(t.N[:,1]>.2); fan=np.exp(-((np.hypot(X-.150,Z-ZB-.063)-.040)/.018)**2)*Pt('back_(psu|panel)'); t.lay(np.clip(fan,0,1)*ss(.3,.6,n)*.7,(.07,.062,.055),.85,name='vent_grime'); t.lay(Pt('back_fan')*ss(.35,.65,t.noise(60,4,65)+.3*t.edge)*.75,(.30,.28,.25),.96,add_h=2e-4,name='lint'); t.lay(bk_*ss(.45,.68,t.noise(34,5,66)+.3*t.crev)*.45,(.34,.31,.27),.96,add_h=1e-4,name='lint'); bleed(t,'back_(scr|slotscr)','(back_panel|back_slot|back_psu)',.03,.004,.55)
    ld=Pt('case_lid'); r0=np.hypot(X,Y-.045); t.lay(ld*(t.up>.8)*(1-ss(.0015,.006,np.abs(r0-.108)))*ss(.3,.6,n)*.5,(.13,.11,.08),.7,name='base_ring'); t.lay(Pt('front_bezel')*(Z<.034)*ss(.45,.72,t.noise(50,4,69,sq=(.35,1,1)))*.35,(.06,.055,.05),.6,name='shoe_scuffs')
    prints(t,'front_bezel',[((rg.uniform(-.2,.2),F,rg.uniform(.02,.125)),FR) for _ in range(9)],3,.7,.008)
keep=M('crt','note_yellow','note_pink','display','led_green','led_amber','disc','label','badge'); finish(t,keep,.62,.36 if setn!='input' else .24,.02 if setn=='case' else 0.,gcol=(.044,.036,.027),dcol=(.36,.34,.30))
