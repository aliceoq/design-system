"""Todas as estampas na paleta Pôr do sol. Uso, na raiz do projeto: python scripts/pintar-estampas.py estrelas
Precisa de numpy, pillow e scipy.
Gera, em versão clara e noturna: a estampa que se repete, o canto grande, o canto pequeno e o topo.
Nos três últimos as peças vão rareando: nenhuma peça é cortada nem fica transparente."""
import sys,zlib,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt,map_coordinates,label
from scipy.spatial import cKDTree
N=960;P=np.pi;nome=sys.argv[1];rng=np.random.default_rng(zlib.crc32(nome.encode())%999)
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)])/255
PAL={k:hx(v) for k,v in dict(pe='#FFCD8C',sa='#FFB496',ro='#F5A0C3',li='#BEA5F0',co='#EB5F78',rx='#825FD2',am='#FFE08C',ma='#D75096',ceu='#A5BEF2',fo='#A3CFB4').items()}
# sombra de cada pigmento à noite: cai para o magenta e o violeta, nunca para o preto (preto vira mostarda e marrom)
SOM={k:hx(v) for k,v in dict(pe='#D8688E',sa='#C04A8C',ro='#9A459F',li='#6647BC',co='#A02A80',rx='#4A2FA6',am='#EE8F86',ma='#86298E',ceu='#5264CC',fo='#437FAE').items()}
NOITE=hx('#2A1C46')
def noturno(a,b,mix,k,luar=0):
    luz=PAL[a]*(1-mix)+PAL[b or a]*mix;som=SOM[a]*(1-mix)+SOM[b or a]*mix;luz=luz*(1-luar)+SOM['li']*luar;som=som*(1-luar)+hx('#3B2A72')*luar
    t=np.clip(.2+.68*k,0,1)[...,None];return som*(1-t)+luz*t
def ruido(esc):
    f=np.fft.fftfreq(N)*N;k=np.hypot(f[:,None],f[None]);r=np.fft.ifft2(np.fft.fft2(rng.standard_normal((N,N)))*np.exp(-(k/esc)**2)).real
    return np.clip(.5+(r-r.mean())/r.std()*.22,0,1).astype('f4')
n1,n2,gr=ruido(5),.65*ruido(7)+.35*ruido(22),ruido(260)
wx=(ruido(14)-.5)*.013+(ruido(55)-.5)*.005;wy=(ruido(14)-.5)*.013+(ruido(55)-.5)*.005
pap=np.clip(1.04-.05*ruido(220)-.03*ruido(400),0,1)
MODOS={'':(1,1),'-canto':(2,1.7),'-mini':(.54,.6),'-base':(1.5,1.2),'-topo':(1,1.2)}
GIRA={'listras','xadrez','retalhos'}   # iguais de ponta-cabeça: basta girar
def smooth(x):x=np.clip(x,0,1);return x*x*(3-2*x)
class Tela:
    def __init__(s,modo):
        s.modo=modo;w,h=MODOS[modo];s.w,s.h=w,h;s.W,s.H=int(w*N),int(h*N);c=lambda a:np.tile(a,(2,2))[:s.H,:s.W]
        s.n1,s.n2,s.gr,s.wx,s.wy=map(c,(n1,n2,gr,wx,wy));s.pap=c(pap)[...,None]*np.array([1,.992,.97],'f4')
        s.luz=s.pap.copy();s.noite=np.zeros_like(s.luz)+NOITE.astype('f4');s.A=np.zeros((s.H,s.W),'f4')
        s.px=modo in('','-topo');s.py=modo==''
    def t(s,x,y):  # 0 no canto cheio, 1 onde acaba. x,y em ladrilhos
        if s.modo=='':return x*0
        if s.modo=='-base' and nome not in GIRA:return np.hypot(x/s.w,(s.h-y)/s.h)
        return y/s.h if s.modo=='-topo' else np.hypot((s.w-x)/s.w,y/s.h)
    def camada(s,ix,d,a,b,k,mix,cobre=0,op=.93,luar=0):
        d3=d[...,None];mix=mix[...,None];alvo=PAL[a]*(1-mix)+PAL[b or a]*mix;c=np.clip(alvo**1.18,.02,1);l=s.luz[ix]
        l=l*(1-cobre*d3)+s.pap[ix]*cobre*d3;s.luz[ix]=l*c**(d*np.clip(k,.05,1.7))[...,None]
        # à noite o pigmento vira guache: onde junta tinta, clareia
        n=noturno(a,b,mix,k,luar);s.noite[ix]=s.noite[ix]*(1-op*d3)+n*op*d3
        s.A[ix]=1-(1-s.A[ix])*(1-d)
    def forma(s,cx,cy,R,teste,a,b=None,f=.8,borda=.6,cobre=0,op=.93,luar=0,limpa=0,rumo=None):
        if nome=='azulejo' and s.modo=='':limpa=max(limpa,1.2)
        m=int(R*N)+12;i=np.arange(int(cy*N)-m,int(cy*N)+m);j=np.arange(int(cx*N)-m,int(cx*N)+m)
        if not s.py:i=i[(i>=0)&(i<s.H)]
        if not s.px:j=j[(j>=0)&(j<s.W)]
        if len(i)<2 or len(j)<2:return
        ix=np.ix_(i%s.H,j%s.W);x=(j/N-cx)[None]+s.wx[ix];y=(i/N-cy)[:,None]+s.wy[ix];q=np.pad(teste(x,y),1,mode='edge');D=edt(q)[1:-1,1:-1] if not q.all() else np.full(x.shape,99.)
        if limpa:   # abre um vão em volta: a peça de baixo termina limpa, sem encostar
            z=np.clip((limpa-(edt(~q)[1:-1,1:-1] if q.any() else 99.))/1.5,0,1);z3=z[...,None] if np.ndim(z) else 0
            if np.ndim(z):s.luz[ix]=s.luz[ix]*(1-z3)+s.pap[ix]*z3;s.noite[ix]=s.noite[ix]*(1-z3)+NOITE*z3;s.A[ix]*=1-z
        k=f*(.75+1.1*(s.n2[ix]-.5)+.3*(s.gr[ix]-.5))+borda*f*np.exp(-D/3.6)
        mix=np.clip((s.n1[ix]-.5)*2+.5+(x+y)/R*.25,0,1)
        if rumo is not None:   # uma pincelada só: carregada de tinta na base, aguada na ponta, com a tinta juntando na beira
            p=np.clip(.5+.5*(x*np.cos(rumo)+y*np.sin(rumo))/R,0,1);k=np.clip(f*(1.35-1.15*p+1.5*(s.n2[ix]-.5)+.12*(s.gr[ix]-.5)),.1,1.7)+borda*f*np.exp(-D/2.2);mix=np.clip(p*1.2-.1+(s.n1[ix]-.5)*1.3,0,1)
        s.camada(ix,np.clip(D/1.7,0,1),a,b,k,mix,cobre,op,luar)
    def chao(s,a,b,f):
        s.camada((slice(None),slice(None)),np.ones((s.H,s.W),'f4'),a,b,f*(.8+1.1*(s.n2-.5)+.3*(s.gr-.5)),np.clip((s.n1-.5)*2+.5,0,1),op=.6,luar=.9)
    def lavado(s,lista,f):
        r=np.random.default_rng(3);Y,X=np.mgrid[0:s.H,0:s.W]/N;fim=smooth(1-s.t(X,Y)*2.1) if s.modo else np.ones((s.H,s.W),'f4');q=np.zeros_like(fim)
        for n,h in enumerate(lista):
            k=np.clip((np.roll(s_l,(n*N//4,n*N//3),(0,1))-.42)*3,0,1);k=np.tile(k,(2,2))[:s.H,:s.W]*fim;s.luz*=(PAL[h]**1.3)[None,None]**(k*f*(.8+.7*(s.n2-.5)))[...,None]
            s.noite=s.noite*(1-.34*k[...,None])+SOM[h]*.4*k[...,None]
        s.A=1-(1-s.A)*(1-fim)
    def salva(s,corte=None):
        for suf,im in(('',s.luz),('-noite',s.noite)):
            im=np.clip(im*(1+(.04 if suf=='' else 0)*(s.gr-.5))[...,None],0,1);o=Image.fromarray((np.dstack([im,s.A])*255).astype('uint8'))
            if s.modo=='-base' and nome in GIRA:o=o.transpose(Image.ROTATE_180)
            if s.modo=='':    # reduz sem marcar a emenda
                g=Image.new('RGBA',(N*3,N*3));[g.paste(o,(a*N,b*N)) for a in range(3) for b in range(3)];o=g.resize((2160,2160),Image.LANCZOS).crop((720,720,1440,1440))
            elif s.modo=='-topo':
                g=Image.new('RGBA',(N*3,s.H));[g.paste(o,(a*N,0)) for a in range(3)];hh=round(s.H*.75);o=g.resize((2160,hh),Image.LANCZOS).crop((720,0,1440,hh))
            else:o=o.resize((round(s.W*.75),round(s.H*.75)),Image.LANCZOS)
            o.save(f'estampas/{nome}{s.modo}{suf}.webp',quality=82,alpha_quality=80,method=4)
def espalha(s,r0,cresce,n=2600,semente=0,evita=(),meu=0):
    """pontos com distância mínima; nos cantos a distância cresce, por isso rareiam"""
    if s.modo=='-mini' and semente==0 and r0>=.17:return [(.33,.18),(.53,.32),(.31,.49)]   # um motivo sempre inteiro no cartão
    r=np.random.default_rng(semente+5);p=[]
    for x,y in r.random((n,2))*[s.w,s.h]:
        t=float(s.t(x,y))
        if s.modo and (t>.93 or (s.modo=='-mini' and x<.14)):continue
        m=r0*(1+cresce*smooth((t-.12)/.8)) if s.modo else r0;ok=True
        for a,b,z in evita:
            dx,dy=abs(a-x),abs(b-y)
            if s.px:dx=min(dx,1-dx)
            if s.py:dy=min(dy,1-dy)
            if dx*dx+dy*dy<(z+meu)**2:ok=False;break
        if not ok:continue
        for a,b in p:
            dx,dy=abs(a-x),abs(b-y)
            if s.px:dx=min(dx,1-dx)
            if s.py:dy=min(dy,1-dy)
            if dx*dx+dy*dy<m*m:ok=False;break
        if ok:p.append((x,y))
    return sorted(p,key=lambda q:-float(s.t(*q))) if s.modo else p
def estrela(R,g):
    def t(x,y):
        a=np.abs((np.arctan2(y,x)+g)%(2*P/5)-P/5);r=np.hypot(x,y);R2=R*.5;px,py=R*np.cos(P/5),R*np.sin(P/5);return (r*np.cos(a)-R2)*py-(r*np.sin(a))*(px-R2)<0
    return t
soltas={'estrelas','bolhas','folhas'}
# ---- motivos inteiros: usados na versão esparsa das estampas de encaixe ----
def gira(g,f):
    c,z=np.cos(g),np.sin(g);return lambda x,y:f(x*c+y*z,-x*z+y*c)
elip=lambda d,ang,a,b,p=0:gira(ang,lambda u,v:((u-d)/a)**2+(v/(b*(1-p*np.clip((u-d)/a,-1,1))))**2<1)
fol=lambda ang,i,f,l:gira(ang,lambda u,v:(u>i)&(u<f)&(np.abs(v)<l*np.sin(P*np.clip((u-i)/(f-i),0,1))**.8))
bola=lambda R:lambda x,y:np.hypot(x,y)<R
def anel(a,b,meio=True):return lambda x,y:(np.hypot(x,y)>a)&(np.hypot(x,y)<b)&((y<0) if meio else True)
def fatia(a,b,t0,t1,v=.0035):
    def t(x,y):
        r=np.hypot(x,y);th=np.arctan2(-y,x)%(2*P);m=(t0+t1)/2;d=np.abs((th-m+P)%(2*P)-P);return(r>a)&(r<b)&(d*r<(t1-t0)/2*r-v)
    return t
def sol(s,x,y,R,g,c):
    s.forma(x,y,R+.02,gira(g,lambda u,v:(np.hypot(u,v)<R)&(v<0)),'am',f=0,borda=0,cobre=1,op=0,limpa=5)
    a,b,e=c;F=lambda t,*k,**q:s.forma(x,y,R,gira(g,t),*k,f=1.,borda=.45,**q)
    F(anel(R*.84,R),*a,limpa=0);F(anel(R*.68,R*.8),*b)
    for k in range(7):F(fatia(R*.3,R*.64,k*P/7,(k+1)*P/7),*(e if k%2 else a))
    F(anel(-1,R*.26),'am','pe')
def arcoiris(s,x,y,R,g,cs):
    s.forma(x,y,R+.02,gira(g,lambda u,v:(np.hypot(u,v)<R)&(v<0)),'am',f=0,borda=0,cobre=1,op=0,limpa=5)
    for k in range(4):s.forma(x,y,R,gira(g,anel(R*(1-.23*(k+1))+.004 if k<3 else -1,R*(1-.23*k)-.002)),*cs[k%len(cs)],f=1.,borda=.45)
def roda(s,x,y,R,cs):
    s.forma(x,y,R+.02,bola(R),'am',f=0,borda=0,cobre=1,op=0,limpa=5)
    s.forma(x,y,R,anel(R*.84,R,False),*cs[0],f=1.);s.forma(x,y,R,anel(R*.67,R*.8,False),*cs[1],f=1.)
    for k in range(14):s.forma(x,y,R,fatia(R*.2,R*.63,k*P/7,(k+1)*P/7),*(('co','ro') if k%2 else('pe','sa')),f=1.)
    s.forma(x,y,R*.2,bola(R*.15),'rx','li',f=1.)
def flor(s,x,y,R,g,a,b,pt):
    for k in range(pt):s.forma(x,y,R*1.1,elip(R*.54,g+k*2*P/pt,R*.5,R*(.42 if pt==5 else .36),-.18),a,b,f=.95,limpa=3)
    s.forma(x,y,R*.3,bola(R*.2),'am','pe',f=1.1,limpa=3)
    for k in range(6):s.forma(x+R*.115*np.cos(k*P/3),y+R*.115*np.sin(k*P/3),R*.05,bola(R*.035),'co','ma',f=1.1)
def folhinha(s,x,y,L,g,a,b):
    s.forma(x,y,L,fol(g,-L/2,L/2,L*.24),a,b,f=.95);s.forma(x,y,L,gira(g,lambda u,v:(np.abs(u)<L*.36)&(np.abs(v)<.0022)),'rx','ceu',f=.8)
def az_grande(s,x,y,R,g):
    for k in range(4):s.forma(x,y,R,fol(g+P/4+k*P/2,R*.1,R*.7,R*.15),'li','ceu',f=1.)
    for k in range(4):s.forma(x,y,R,fol(g+k*P/2,R*.12,R,R*.25),'ro','co',f=1.,limpa=3)
    for k in range(4):s.forma(x,y,R,fol(g+k*P/2,R*.34,R*.82,R*.08),'am','pe',f=1.1,limpa=2)
    s.forma(x,y,R*.2,bola(R*.13),'rx','li',f=1.,limpa=3)
def az_roseta(s,x,y,R,g):
    for k in range(12):s.forma(x,y,R,elip(R*.72,g+k*P/4,R*.27,R*.25),'ma','ro',f=.9,limpa=2)
    for k in range(12):s.forma(x,y,R,elip(R*.42,g+k*P/4+P/8,R*.3,R*.15,-.4),*(('li','rx') if k%2 else('pe','am')),f=1.,limpa=3)
    s.forma(x,y,R*.2,bola(R*.13),'co','sa',f=1.1,limpa=3)
def az_mini(s,x,y,R,g,n=0):
    for k in range(6):s.forma(x,y,R,elip(R*.6,g+k*P/3,R*.38,R*.24,-.3),*(('li','ceu') if (k+n)%2 else('sa','ro')),f=1.)
    s.forma(x,y,R*.3,bola(R*.17),'co','ma',f=1.1)
def risco(linhas,h):      # traço de pincel redondo que segue uma ou mais linhas
    def t(x,y):
        m=np.full(np.broadcast(x,y).shape,9.)
        for p in linhas:
            for (ax,ay),(bx,by) in zip(p[:-1],p[1:]):
                dx,dy=bx-ax,by-ay;u=np.clip(((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy+1e-12),0,1);m=np.minimum(m,np.hypot(x-ax-u*dx,y-ay-u*dy))
        return m<h
    return t
def curva(*p,n=14):
    t=np.linspace(0,1,n)[:,None];a,b,c,d=map(np.array,p);return[tuple(q) for q in (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d]
def caixa(w,h,q,dx=0,dy=0):return lambda x,y:np.hypot(np.maximum(np.abs(x-dx)-w+q,0),np.maximum(np.abs(y-dy)-h+q,0))<q
def poli(pts):
    def t(x,y):
        d=np.zeros(np.broadcast(x,y).shape,bool)
        for (ax,ay),(bx,by) in zip(pts,pts[1:]+pts[:1]):
            if ay!=by:d^=((ay>y)!=(by>y))&(x<(bx-ax)*(y-ay)/(by-ay)+ax)
        return d
    return t
_m=lambda ls:[[(-x,y) for x,y in l] for l in ls]
_ch=curva((.18,-.5),(-.12,-.52),(.12,-.06),(-.16,0))+curva((-.16,0),(.12,.06),(-.12,.52),(.18,.5));_pa=curva((.14,-.5),(-.16,-.25),(-.16,.25),(.14,.5));_mn=[(.16,-.3),(-.2,0),(.16,.3)]
SIMB={'abertas':[[(x-.35,y) for x,y in _ch],[(.35-x,y) for x,y in _ch]],'chaves':[[(x-.28,y) for x,y in _ch],[(.28-x,y) for x,y in _ch]],'tag':[[(x-.42,y) for x,y in _mn],[(.09,-.42),(-.09,.42)],[(.42-x,y) for x,y in _mn]],'seta':[[(-.42,-.12),(.1,-.12)],[(-.42,.12),(.1,.12)],[(.14,-.34),(.46,0),(.14,.34)]],
 'ponto':[[(0,-.2),(0,-.19)],[(.02,.16),(-.07,.38)]],'cerca':[[(-.1,-.4),(-.2,.4)],[(.2,-.4),(.1,.4)],[(-.36,-.15),(.38,-.15)],[(-.38,.15),(.36,.15)]],'paren':[[(x-.36,y) for x,y in _pa],[(.36-x,y) for x,y in _pa],[(-.13,0),(-.12,0)],[(.12,0),(.13,0)]],'mais':[[(-.26,0),(.26,0)],[(0,-.26),(0,.26)]]}
def simbolo(s,x,y,k,T,g,a,b):s.forma(x,y,T*.62,gira(g,risco([[(p*T,q*T) for p,q in l] for l in SIMB[k]],T*.082)),a,b,f=1.05,borda=.45,limpa=3)
def cursor(s,x,y,T,g,a,b):s.forma(x,y,T,gira(g,poli([(p*T,q*T) for p,q in[(-.32,-.5),(-.32,.36),(-.12,.18),(.02,.5),(.17,.43),(.03,.12),(.3,.1)]])),a,b,f=1.1,borda=.5,limpa=4)
def coracao(s,x,y,T,g,a,b):s.forma(x,y,T,gira(g,lambda u,v:((u/T*1.25)**2+(-v/T*1.25+.1)**2-.32)**3-(u/T*1.25)**2*(-v/T*1.25+.1)**3*1.7<0),a,b,f=1.05,limpa=3)
def janela(s,x,y,w,h,g,c,tipo):
    a,b=c;R=np.hypot(w,h)+.01;F=lambda t,*k,**q:s.forma(x,y,R,gira(g,t),*k,**q);bar=.03
    F(caixa(w,h,.022),a[0],a[1],f=1.,borda=.5,cobre=1,limpa=5)                       # moldura e barra de título
    F(caixa(w-.009,h-bar/2-.0075,.012,0,bar/2-.0015+.001),*b,f=.34,borda=.35,cobre=1,limpa=2,luar=.6,op=.6)     # tela
    for k,p in enumerate(('am','ro','ceu')):F(lambda u,v:np.hypot(u+w-.024-k*.024,v+h-.0185)<.0078,p,f=.9,cobre=1,limpa=1.5)
    top=-h+bar+.03
    if tipo==0:
        for k,l in enumerate((.72,.45,.6)):
            yy=top+k*.032
            if yy<h-.018:F(risco([[(-w+.032,yy),(-w+.032+l*(2*w-.064),yy)]],.0085),*[('ma','ro'),('li','rx'),('pe','sa')][k],f=1.)
    elif tipo==1:F(lambda u,v:((u/.052)**2+((.018-v)/.052+.1)**2-.32)**3-(u/.052)**2*((.018-v)/.052+.1)**3*1.7<0,'co','ma',f=1.)
    else:
        F(lambda u,v:np.hypot(u-w*.35,v+h*.15)<.021,'am','pe',f=1.1);F(poli([(-w+.02,h-.02),(-w*.35,-h*.05),(w*.05,h*.45),(w*.35,h*.15),(w-.02,h-.02)]),'li','rx',f=.9)
def commit(s,x,y,R,a,b):
    s.forma(x,y,R+.01,bola(R),a,b,f=1.15,cobre=1,limpa=4);s.forma(x,y,R,bola(R*.42),'am','pe',f=.8,cobre=1,limpa=1.5)
def ramo(s,x,y,T,g,c,m=1):   # tronco, um branch que sai dele, folhas de pincelada e três flores (os commits)
    a,b=c;G=lambda u,v:((m*u*np.cos(g)-v*np.sin(g))*T,(m*u*np.sin(g)+v*np.cos(g))*T);L=lambda c:[G(u,v) for u,v in c]
    tronco=curva((.02,.5),(-.2,.2),(.1,-.08),(-.06,-.36),n=20);galho=curva((-.045,.16),(.1,.1),(.27,.08),(.27,-.12),n=16)
    ch=0 if s.modo else .8;s.forma(x,y,T*.6,risco([L(galho)],T*.017),'fo','ceu',f=1.25,borda=.3,cobre=ch);s.forma(x,y,T*.6,risco([L(tronco)],T*.02),'fo','ceu',f=1.35,borda=.3,cobre=ch)
    for (u,v),(du,dv),C in(((-.055,.27),(-.8,-.45),.27),((-.0,-.02),(-.85,-.5),.27),((.0,.37),(.85,-.3),.25),((.15,.095),(.75,.5),.2),((.0,-.13),(.75,-.65),.2)):
        dx,dy=G(du,dv);an=np.arctan2(dy,dx);px,py=G(u,v);C*=T;l=C*.24
        def t(p,q,an=an,C=C,l=l):
            w=(p*np.cos(an)+q*np.sin(an))/C+.5;z=-p*np.sin(an)+q*np.cos(an);return (w>0)&(w<1)&(np.abs(z)<l*np.sin(P*np.clip(w,0,1)**.75)**.85)&~((np.abs(z)<.002)&(w>.1)&(w<.7))
        s.forma(x+px+np.cos(an)*C/2,y+py+np.sin(an)*C/2,C/2,t,'fo','ceu',f=1.05,borda=.4,rumo=an,cobre=0 if s.modo else .85,limpa=0 if s.modo else 1.5)
    for (u,v),R,k in(((-.06,-.4),.115,a),((.27,-.16),.095,b),((-.045,.16),.06,a)):
        px,py=G(u,v);R*=T;s.forma(x+px,y+py,R*1.2,lambda p,q,R=R:np.hypot(p,q)<R*(1+.09*np.cos(5*np.arctan2(q,p))),*k,f=1.1,borda=.5,cobre=1,limpa=3,rumo=1.)
        s.forma(x+px,y+py,R*.5,bola(R*.34),'am','pe',f=1.,cobre=1,limpa=2)
def trabalho(s):
    r=np.random.default_rng(21);par=[('ma','ro'),('li','ceu'),('pe','am'),('co','sa'),('rx','li'),('sa','pe')];pinta=lambda ev,r0,z,meu,cr=1.5:[s.forma(x,y,.03,bola(r.uniform(.011,.02)),*par[n%6],f=1.) for n,(x,y) in enumerate(espalha(s,r0,cr,semente=z,evita=ev,meu=meu))]
    if nome=='codigo':
        if not s.modo:
            s.chao('li','ro',.36);Q=10;rec=[0,.07,.14,.14,.07,.14,.21,.07,.07,0]
            for l in range(Q):
                x=rec[l]+.01;fim=1+rec[l]-.035
                while x<fim-.05:
                    w=min(r.choice([.05,.08,.12,.17,.23]),fim-x);w=w if fim-x-w>.075 else fim-x;s.forma(x+w/2,(l+.5)/Q,w/2+.05,caixa(w/2,.031,.031),*par[r.integers(6)],f=.95,borda=.45,limpa=1);x+=w+.024
        else:
            pts=espalha(s,.2,1.1);ev=[(x,y,.09) for x,y in pts];ks=['chaves','tag','seta','paren','cerca','tag','chaves']
            for n,(x,y) in enumerate(pts):simbolo(s,x,y,ks[n%7],r.uniform(.17,.2),r.uniform(-.3,.3),*par[n*5%6])
            p2=espalha(s,.12,1.4,semente=2,evita=ev,meu=.04);ev+=[(x,y,.04) for x,y in p2]
            for n,(x,y) in enumerate(p2):simbolo(s,x,y,['ponto','mais'][n%2],.1,r.uniform(-.3,.3),*par[(n+1)%6])
    elif nome=='simbolos' and not s.modo:   # fileiras alternadas: cobre tudo sem buraco, e vizinhos nunca repetem símbolo nem cor
        s.chao('ro','li',.36);ks=['abertas','tag','seta','paren','cerca'];feitos=[]
        for l in range(6):
            for k in range(4):
                x=(k+.25+.5*(l%2))/4+r.uniform(-.008,.008);y=(l+.5)/6+r.uniform(-.008,.008)
                viz=[f for f in feitos if np.hypot(min(abs(f[0]-x),1-abs(f[0]-x)),min(abs(f[1]-y),1-abs(f[1]-y)))<.3]
                S=min(range(5),key=lambda i:(sum(f[2]==i for f in viz),sum(f[2]==i for f in feitos),r.random()));C=min(range(6),key=lambda i:(sum(f[3]==i for f in viz),sum(f[3]==i for f in feitos),r.random()))
                feitos.append((x,y,S,C));simbolo(s,x,y,ks[S],r.uniform(.158,.172)*(.93 if S==0 else 1),r.uniform(-.2,.2),*par[C])
                simbolo(s,x+.125,y+r.uniform(-.012,.012),['ponto','mais'][(k+l)%2],.075,r.uniform(-.25,.25),*par[(C+3)%6])
        s.A[:]=1   # o vão em volta de cada símbolo é papel, não buraco
    elif nome=='simbolos':
        pts=espalha(s,.2,1.1);ev=[(x,y,.09) for x,y in pts];ks=['tag','abertas','paren','seta','cerca']
        for n,(x,y) in enumerate(pts):simbolo(s,x,y,ks[n%5],r.uniform(.17,.2),r.uniform(-.3,.3),*par[(n*5+2)%6])
        p2=espalha(s,.12,1.4,semente=2,evita=ev,meu=.04)
        for n,(x,y) in enumerate(p2):simbolo(s,x,y,['mais','ponto'][n%2],.1,r.uniform(-.3,.3),*par[(n+3)%6])
    elif nome=='janelas':
        if not s.modo:s.chao('ceu','li',.42)
        pts=espalha(s,.27 if s.modo else .235,.8);ev=[(x,y,.13) for x,y in pts]
        for n,(x,y) in enumerate(sorted(pts,key=lambda q:q[1])):janela(s,x,y,[.13,.115,.125][n%3],[.095,.09,.1][n%3],r.uniform(-.12,.12),[(('rx','li'),('ro','ro')),(('ma','ro'),('am','pe')),(('co','sa'),('li','ceu')),(('li','ceu'),('sa','ro'))][n%4],n%3)
        p2=espalha(s,.13,1.3,semente=2,evita=ev,meu=.035);ev+=[(x,y,.04) for x,y in p2]
        for n,(x,y) in enumerate(p2):cursor(s,x,y,.085,r.uniform(-.25,.15),*par[n*5%6]) if n%2==0 else coracao(s,x,y,.055,r.uniform(-.3,.3),*par[n%6])
        pinta(ev,.08,3,.015)
    else:
        if not s.modo:
            s.chao('li','ceu',.26);C=[('ma','ro'),('rx','li'),('co','sa'),('pe','am')]
            for n,(x,y) in enumerate(espalha(s,.066,0,semente=4)):   # folhas claras ao fundo, tom sobre tom: nenhuma barra fica vazia
                an=r.random()*2*P;s.forma(x,y,.042,fol(an,-.042,.042,.021),*[('li','ceu'),('ro','li'),('fo','ceu'),('ceu','li'),('li','ro')][n%5],f=.5,borda=.35,op=.62,luar=.3,rumo=an)
            for c in range(4):       # um galho por casa, encaixado no vão dos vizinhos e inclinado: não toca em ninguém nem forma coluna
                for l in range(2):
                    n=c+l*3;x=(c+.5)/4;y=((l+.25+.5*(c%2))/2)%1;m=1 if (c//2+l)%2 else -1;g=[.42,-.38,-.45,.36][(c+l*2)%4]
                    ramo(s,x+[.02,-.015][l],y+r.uniform(-.012,.012),.315,g,(C[n%4],C[(n+1)%4]),m)
                    q=(y+.25)%1;X0=x-[.02,-.015][l]                  # raminho pequeno no vão
                    for lado in(-1,1):
                        an=-P/2+lado*.85+g*-.6;s.forma(X0+np.cos(an)*.03,q+np.sin(an)*.03,.028,fol(an,-.028,.028,.0135),'fo','ceu',f=.95,borda=.4,rumo=an)
                    s.forma(X0,q-.004,.03,bola(.0155),*C[(n+2)%4],f=1.1,cobre=1,limpa=2);s.forma(X0,q-.004,.01,bola(.0055),'am','pe',f=1.,cobre=1)
                    for dx,dy,R in((.052,.035,.0085),(-.05,.03,.0065)):s.forma(X0+dx,(q+dy)%1,.02,bola(R),*C[(n+3)%4],f=1.1)
        else:
            pts=espalha(s,.27,.8);ev=[(x,y,.13) for x,y in pts]
            C=[('ma','ro'),('rx','li'),('co','sa'),('li','ceu'),('pe','sa')]
            for n,(x,y) in enumerate(pts):ramo(s,x,y,.3,r.uniform(-.4,.4),(C[n%5],C[(n*2+1)%5]),1 if n%2 else -1)
            for n,(x,y) in enumerate(espalha(s,.12,1.4,semente=2,evita=ev,meu=.04)):s.forma(x,y,.04,bola([.017,.011][n%2]),*par[n%6],f=1.1)
def desenha_motivos(s):
    r=np.random.default_rng(12);par=[('pe','am'),('co','sa'),('ma','ro'),('li','ceu'),('sa','co'),('rx','li')]
    if nome=='leques':
        pts=espalha(s,.185,1.7);ev=[(x,y-.05,.13) for x,y in pts]
        for n,(x,y) in enumerate(sorted(pts,key=lambda q:q[1])):sol(s,x,y,.15*r.uniform(.92,1.04),r.uniform(-.28,.28),(par[n*2%6],par[(n*2+1+n//3)%6],par[(n+3)%6]))
        for n,(x,y) in enumerate(espalha(s,.12,1.6,semente=2,evita=ev,meu=.045)):s.forma(x,y,.03,bola(r.uniform(.014,.026)),*par[n%6],f=1.)
    elif nome=='arcos':
        pts=espalha(s,.2,1.6);ev=[(x,y,.15) for x,y in pts]
        for n,(x,y) in enumerate(sorted(pts,key=lambda q:q[1])):
            if n%3==1:roda(s,x,y,.125,[par[3],par[0]])
            else:arcoiris(s,x,y+.045,.148,r.uniform(-.5,.5),[par[(n+k)%6] for k in range(4)])
        for n,(x,y) in enumerate(espalha(s,.12,1.6,semente=2,evita=ev,meu=.04)):s.forma(x,y,.03,bola(r.uniform(.014,.026)),*par[n%6],f=1.)
    elif nome=='jardim':
        pts=espalha(s,.2,1.15);ev=[(x,y,.105) for x,y in pts]
        for n,(x,y) in enumerate(pts):flor(s,x,y,.112*r.uniform(.92,1.05),r.random()*P,*[('co','ro'),('rx','li'),('ma','ro')][n%3],5 if n%3 else 6)
        for n,(x,y) in enumerate(espalha(s,.105,1.5,semente=2,evita=ev,meu=.04)):folhinha(s,x,y,.085,r.random()*2*P,*[('fo','ceu'),('fo','am'),('li','ceu')][n%3])
    elif nome=='azulejo':
        if not s.modo:s.chao('pe','am',.5)
        pts=espalha(s,.27 if s.modo else .25,.75);ev=[(x,y,.135) for x,y in pts]
        for n,(x,y) in enumerate(pts):(az_roseta if n%2 else az_grande)(s,x,y,.115 if n%2 else .145,r.random()*P)
        p2=espalha(s,.12,1.2,semente=2,evita=ev,meu=.035);ev+=[(x,y,.055) for x,y in p2]
        for n,(x,y) in enumerate(p2):az_mini(s,x,y,.052,r.random()*P,n) if n%2 else folhinha(s,x,y,.095,r.random()*2*P,'fo','ceu')
        for n,(x,y) in enumerate(espalha(s,.07,2.,semente=3,evita=ev,meu=.012)):s.forma(x,y,.02,bola(.012),*par[(n*5+1)%6],f=1.1)
    elif nome=='ondas':
        for n,(x,y) in enumerate(espalha(s,.2,.9)):
            L,h,g=r.uniform(.1,.13),.042,r.uniform(-.16,.16)
            s.forma(x,y,L+h+.03,gira(g,lambda u,v:np.hypot(np.maximum(np.abs(u)-L,0),v-.034*np.sin(u*2*P*4.2))<h),*[('li','ceu'),('ro','li'),('rx','li'),('sa','ro'),('pe','sa')][n*2%5],f=1.,limpa=4)
if nome=='estrelas':s_l=ruido(3.2)
def desenha_soltas(s):
    r=np.random.default_rng(8)
    if nome=='estrelas':
        s.lavado(['ro','am','li','ceu'],.55);cs=[('co','sa'),('am','pe'),('li','ceu'),('ma','ro'),('ceu','li'),('pe','sa'),('rx','li')]
        for x,y in espalha(s,.135,1.6,semente=1):R=r.uniform(.075,.1);s.forma(x,y,R,estrela(R,r.random()*2),*cs[r.integers(7)],f=.3,borda=.7,cobre=.55,op=.4,luar=.55)
        for n,(x,y) in enumerate(espalha(s,.175,1.5)):R=r.uniform(.085,.108);s.forma(x,y,R,estrela(R,r.random()*2),*cs[(n*3+n//7)%7],f=1.,borda=.5,cobre=.88,op=.96)
    elif nome=='bolhas':
        cs=[('ro','sa'),('li','ceu'),('pe','am'),('co','ro'),('rx','li'),('ceu','li')]
        if not s.modo:s.chao('li','ro',.42)
        for n,(x,y) in enumerate(espalha(s,.112 if s.modo else .083,2.2)):R=[.092,.058,.076,.036][r.integers(4)]*r.uniform(.9,1.1);s.forma(x,y,R,lambda u,v:np.hypot(u,v)<R,*cs[(n*5+n//6)%6],f=.75,borda=.7,op=.8,cobre=0 if s.modo else .72)
    else:
        vs=[('fo','ceu'),('li','ro'),('fo','am'),('rx','ceu'),('co','pe'),('ceu','li')]
        def pinc(x,y,an,L,l,v,f,veia=1,**q):   # x,y é a base da folha
            def t(u,w):
                a=(u*np.cos(an)+w*np.sin(an))/L+.5;b=-u*np.sin(an)+w*np.cos(an);b=b-.1*L*np.sin(P*np.clip(a,0,1));fora=(a>0)&(a<1)&(np.abs(b)<l*np.sin(P*np.clip(a,0,1)**.72)**.85)
                return fora&~((np.abs(b)<.0023)&(a>.06)&(a<.72)) if veia else fora
            s.forma(x+np.cos(an)*L/2,y+np.sin(an)*L/2,L/2,t,*v,f=f,rumo=an,**q)
        def galho(x,y,g,L,v,f,**q):
            cur=r.uniform(-.9,.9);a=g-cur/2;px,py=x-np.cos(g)*L/2,y-np.sin(g)*L/2;n=7;hs=[]
            for k in range(n):hs.append((px,py,a));px+=np.cos(a)*L/n;py+=np.sin(a)*L/n;a+=cur/n
            hs.append((px,py,a));linha=[(p[0]-x,p[1]-y) for p in hs]
            s.forma(x,y,L*.62,risco([linha],.0042),'fo' if v[0] in('fo','ceu') else v[0],'rx',f=f*.95,borda=.3)
            for k,(a0,b0,an) in enumerate(hs[1:-1]):
                C=L*(.46-.032*k)*r.uniform(.88,1.1);la=1 if k%2 else -1;pinc(a0,b0,an+la*r.uniform(.7,1.),C,C*.25,v,f*r.uniform(.75,1.15),veia=k%3!=1,**q)
            pinc(hs[-1][0],hs[-1][1],hs[-1][2]+r.uniform(-.2,.2),L*.32,L*.075,v,f,veia=0,**q)
        if not s.modo:
            s.chao('fo','ceu',.24)
            for n,(x,y) in enumerate(espalha(s,.2,1,semente=7)):   # folhas ao fundo, só água com um pouco de cor
                galho(x,y,r.random()*2*P,.42,vs[(n*5+1)%6],.32,borda=.25,op=.5,luar=.6)
        pts=espalha(s,.29 if s.modo else .215,.9);ev=[(x,y,.12) for x,y in pts]
        for n,(x,y) in enumerate(pts):galho(x,y,[.7,2.4,4.,5.5][n%4]+r.uniform(-.45,.45),.33,vs[(n*2+n//3)%6],1.,borda=.4,op=.95,limpa=0 if s.modo else 1.5)
        for n,(x,y) in enumerate(espalha(s,.13,1.5,semente=2,evita=ev,meu=.03)):
            for h in range(3):o=h*2.1+x*9;s.forma(x+.021*np.cos(o),y+.021*np.sin(o),.016,bola([.013,.01,.015][h]),'co','sa',f=1.,rumo=o)
# ---- estampas de peças encaixadas: um mapa de peças ----
Y,X=np.mgrid[0:N,0:N]/N;rot=np.zeros((N,N),np.int32);cores=[('pe','pe',0,None)];G=None;gap=3.5
def poe(m,a,b=None,f=1.):cores.append((a,b or a,f,G));rot[m]=len(cores)-1
dd=lambda cx,cy:((X-cx+.5)%1-.5,(Y-cy+.5)%1-.5)
def elipse(cx,cy,dist,ang,a,b,ponta=0):x,y=dd(cx,cy);u=x*np.cos(ang)+y*np.sin(ang)-dist;v=-x*np.sin(ang)+y*np.cos(ang);return(u/a)**2+(v/(b*(1-ponta*np.clip(u/a,-1,1))))**2<1
def disco(cx,cy,r):x,y=dd(cx,cy);return np.hypot(x,y)<r
def folha(cx,cy,ang,i,f,l):x,y=dd(cx,cy);u=(x*np.cos(ang)+y*np.sin(ang)-i)/(f-i);v=-x*np.sin(ang)+y*np.cos(ang);return(u>0)&(u<1)&(np.abs(v)<l*np.sin(P*np.clip(u,0,1))**.8)
def traco(pts,larg):
    im=Image.new('1',(N,N));dr=ImageDraw.Draw(im)
    for(a,b),w in zip(np.array(pts)*N,larg):w*=N/2;dr.ellipse((a-w,b-w,a+w,b+w),fill=1)
    return np.array(im)
if nome=='azulejo':
    gap=2.5;G=(.5,.5,1.);q=np.minimum.reduce([np.hypot(*dd(.5+a,.5+b))-.165 for a,b in((.15,0),(-.15,0),(0,.15),(0,-.15))]);poe(np.abs(q)<.015,'ma','co')
    for k in range(4):
        a=P/4+k*P/2;G=(.5+.36*np.cos(a),.5+.36*np.sin(a),.9);poe(folha(.5,.5,a,.29,.47,.036),'fo','ceu')
        for s in(1,-1):
            t=np.linspace(0,1,260);bx,by=.5+.355*np.cos(a+s*.36),.5+.355*np.sin(a+s*.36);r=.062*(1-t)**.75+.004;th=a+P+s*t*3.4*P;poe(traco(np.c_[bx+r*np.cos(th),by+r*np.sin(th)],.014+.022*t**6),'ma','co')
    G=(0,0,1.)
    for k in range(4):poe(folha(0,0,k*P/2,.03,.2,.055),'ro','co')
    for k in range(4):poe(folha(0,0,k*P/2,.07,.165,.016),'am','pe')
    for k in range(4):poe(folha(0,0,P/4+k*P/2,.03,.13,.03),'li','ceu')
    poe(disco(0,0,.03),'rx')
    for cx,cy in((.5,0),(0,.5)):
        G=(cx,cy,.8)
        for k in range(6):poe(elipse(cx,cy,.05,k*P/3+(P/6 if cx else 0),.036,.022,-.3),'li' if k%2 else 'sa','ro')
        poe(disco(cx,cy,.018),'co')
    G=(.5,.5,1.)
    for k in range(12):poe(elipse(.5,.5,.1,k*P/4,.045,.045),'ro','sa')
    poe(disco(.5,.5,.1),'ro','sa')
    for k in range(12):poe(elipse(.5,.5,.066,k*P/4+P/8,.048,.024,-.4),'li' if k%2 else 'pe','rx' if k%2 else 'am')
    poe(disco(.5,.5,.021),'co')
elif nome=='jardim':
    pts=rng.random((330,2))
    for _ in range(3):
        t=cKDTree(pts,boxsize=1);q,ii=t.query(pts,2);v=pts-pts[ii[:,1]];v-=np.round(v);pts=(pts+v/np.maximum(q[:,1:],1e-6)*.007)%1
    ii=cKDTree(pts,boxsize=1).query(np.c_[X.ravel(),Y.ravel()])[1].reshape(N,N);vs=['fo','li','ceu','fo','pe','am']
    for i in range(len(pts)):poe(ii==i,vs[rng.integers(6)],vs[rng.integers(6)],.75)
    for n in range(16):
        l,c=divmod(n,4);cx,cy=(c+.5*(l%2)+.5+rng.uniform(-.08,.08))/4,(l+.5+rng.uniform(-.08,.08))/4;z=(n*5+n//4)%3;a,b=[('co','ro'),('rx','li'),('ma','ro')][z];R=.118+rng.uniform(-.008,.012);r0=rng.random()*P;pt=5 if n%3 else 6;G=(cx,cy,1.);ar=np.zeros((N,N),bool)
        for k in range(pt):ar|=elipse(cx,cy,R*.54,r0+k*2*P/pt,R*.6,R*.5)
        rot[ar]=0
        for k in range(pt):poe(elipse(cx,cy,R*.54,r0+k*2*P/pt,R*.5,R*(.42 if pt==5 else .36),-.18),a,b)
        rot[disco(cx,cy,R*.3)]=0;poe(disco(cx,cy,R*.1),'pe','co')
        for k in range(9):poe(disco(cx+R*.2*np.cos(k*2*P/9),cy+R*.2*np.sin(k*2*P/9),R*.06),'pe')
elif nome=='arcos':
    gap=5;g=4;cx=np.floor(X*g).astype(int);cy=np.floor(Y*g).astype(int);u=X*g%1;v=Y*g%1;par=[('li','ceu'),('ro','sa'),('pe','am'),('rx','li'),('ro','li')];esc=rng.integers(0,4,(g,g))
    for a,b in((0,0),(0,1),(1,0),(1,1)):
        e={(0,0):3,(0,1):2,(1,0):1,(1,1):0}[(a,b)];esc[(1+a)%4,(1+b)%4]=e;esc[(3+a)%4,(3+b)%4]=e
    for j in range(g):
        for i in range(g):
            G=((i+.5)/g,(j+.5)/g,1.);c=(cx==i)&(cy==j);e=esc[j,i];uu=1-u if e&1 else u;vv=1-v if e&2 else v;r=np.hypot(uu,vv);th=np.arctan2(vv,uu);flor=(i in(1,2) and j in(1,2)) or(i in(3,0) and j in(3,0))
            poe(c&(r>=1),*par[(i*2+j)%5]);poe(c&(r>=1)&(np.hypot(1-uu,1-vv)<.27),*par[(i+j*3+2)%5])
            for k in range(4):
                if not(flor and k>1):poe(c&(r<1-k*.17)&(r>=1-(k+1)*.17),*(par[k%5] if flor else par[(k+i+j*2)%5]))
            if flor:
                for s in range(4):poe(c&(r<.66)&(th>=s*P/8)&(th<(s+1)*P/8),*(('co','ro') if s%2 else('pe','sa')))
                poe(c&(r<.17),'rx','li')
            else:poe(c&(r<.32),*par[(i+j+3)%5])
elif nome=='leques':
    vistos={};C,L=3,6;pal=[('pe','am'),('co','sa'),('ma','ro'),('li','ro'),('sa','co')]
    for l in range(-1,L+2):
        for c in range(C):
            x0=(c+.5*(l%2))/C;y0=(l+1)/L;dx=(X-x0+.5)%1-.5;dy=Y-y0;r=np.hypot(dx,dy)*2*C;m=(r<1)&(dy<1/L)
            if not m.any():continue
            G=(x0%1,(y0-.06)%1,1.);q=(l%L)*2+c*3;a,b,e=pal[q%5],pal[(q+1)%5],pal[(q+3)%5];th=np.arctan2(-dy,dx);poe(m,*a,1.1);poe(m&(r<.8),*b,1.1)
            for s in range(7):poe(m&(r<.64)&(th>=s*P/7)&(th<(s+1)*P/7+.01),*(e if s%2 else a),1.)
            poe(m&(r<.27),'am','pe',1.2)
            # a mesma escama dos dois lados da emenda usa o mesmo número: sem linha
            ini=len(cores)-10
            if (l%L,c) in vistos:
                for q0 in range(10):rot[rot==ini+q0]=vistos[l%L,c]+q0
            else:vistos[l%L,c]=ini
elif nome=='retalhos':
    gap=.6;g=5;cs=[('co','ro'),('ro','li'),('li','ceu'),('am','pe'),('pe','sa'),('sa','ro'),('ceu','li'),('am','am')];mt=np.zeros((g,g),int)-1
    for l in range(g):
        for c in range(g):
            op=[v for v in range(8) if v not in(mt[l-1,c],mt[l,c-1],mt[(l+1)%g,c],mt[l,(c+1)%g])];mt[l,c]=op[rng.integers(len(op))];poe((np.floor(X*g)==c)&(np.floor(Y*g)==l),*cs[mt[l,c]],.95)
elif nome=='ondas':
    gap=4;q=8;cs=[('li','ceu'),('ro','li'),('rx','li'),('sa','ro')];e=Y*q+.42*np.sin(2*P*3*X);l=np.floor(e).astype(int)%q
    for i in range(q):
        for s in range(3):poe((l==i)&(np.floor(X*3+i*.37)%3==s),*cs[i%4])
def desenha_pecas(s):
    global rot
    lx=3 if s.modo=='-topo' else 2;R=np.tile(rotw,(2,lx))[:s.H,:(3*N if lx==3 else s.W)]
    if nome=='ondas' and s.modo=='':R=np.tile((ondw),(1,1))
    b=np.zeros(R.shape,bool);v=[(0,1),(1,1)]
    p=np.pad(R,40,mode='wrap' if s.modo=='' else 'edge');bb=np.zeros(p.shape,bool)
    for ax in(0,1):bb|=p!=np.roll(p,1,ax)
    D=edt(~bb)[40:-40,40:-40];viva=(R>0)&(D>gap*.5)
    if s.modo:
        lab,n=label(viva);idx=np.arange(1,n+1);area=np.bincount(lab.ravel(),minlength=n+1)[1:];yy,xx=np.mgrid[0:R.shape[0],0:R.shape[1]];cx=np.bincount(lab.ravel(),xx.ravel(),n+1)[1:]/area/N;cy=np.bincount(lab.ravel(),yy.ravel(),n+1)[1:]/area/N
        cor_=np.zeros(n+1,int);cor_[lab.ravel()]=R.ravel();fica=np.zeros(n+1,bool)
        for i in range(n):
            g=cores[cor_[i+1]][3];x,y,peso=cx[i],cy[i],(1.25 if nome=='jardim' else 1.)
            if g:x,y,peso=g[0]+round(x-g[0]),g[1]+round(y-g[1]),1/g[2]
            tt=float(s.t(np.float64(x-(1 if lx==3 else 0)),np.float64(max(y,0))))*peso;chave=f'{round((x%1)*100)%100}|{round(y*100)}' if lx==3 else f'{round(x*100)}|{round(y*100)}'
            if s.modo=='-mini':tt=9 if x<.15 else tt*.62
            u=zlib.crc32((nome+chave).encode())/2**32;fica[i+1]=u<np.clip(1-(tt-.3)/(.62 if g is None and nome=='jardim' else .68),0,1)
        # peças minúsculas soltas viram sujeira
        fica[1:]&=(area>N*N*.00012)|np.array([cores[c][3] is not None for c in cor_[1:]],bool) if n else True
        fora=~fica[lab]&(lab>0);viva=viva&~fora
        # devolve a borda que o rótulo não alcançou
        D=np.where(fora,0,D)
        d=np.clip((D-gap*.5)/1.7,0,1)*viva
    else:d=np.clip((D-gap*.5)/1.7,0,1)*(R>0)
    if lx==3:R,D,d=R[:,N:2*N],D[:,N:2*N],d[:,N:2*N]
    des=np.random.default_rng(1).random(len(cores))[R];F=np.array([c[2] for c in cores])[R];nomes=list(PAL);ia=np.array([nomes.index(c[0]) for c in cores])[R];ib=np.array([nomes.index(c[1]) for c in cores])[R]
    mix=np.clip((s.n1-.5)*2.2+.5+(des-.5)*.5,0,1)[...,None];T=np.array(list(PAL.values()));alvo=T[ia]*(1-mix)+T[ib]*mix
    k=np.clip((.66+.8*(s.n2-.5)+.35*(des-.5)+.55*np.exp(-np.maximum(D-gap*.5,0)/4.5)+.3*(s.gr-.5))*F,.12,1.6);d3=d[...,None]
    s.luz=s.pap*np.clip(alvo**1.18,.02,1)**(d*k)[...,None];T2=np.array(list(SOM.values()));som=T2[ia]*(1-mix)+T2[ib]*mix;luz=alvo
    if nome=='jardim':   # à noite o mosaico recua para o violeta e as flores aparecem
        m=np.array([c[3] is None for c in cores])[R][...,None];az=des[...,None];luz=np.where(m,hx('#43358A')*(1-az)+hx('#57459F')*az,luz);som=np.where(m,hx('#30225C')*(1-az)+hx('#382B72')*az,som)
    tn=np.clip(.2+.75*k,0,1)[...,None];s.noite=s.noite*(1-.97*d3)+(som*(1-tn)+luz*tn)*.97*d3;s.A=d.astype('f4')
gy,gx=np.mgrid[0:N,0:N];warp=lambda m:map_coordinates(m,[(gy+wy*N)%N,(gx+wx*N)%N],order=0,mode='grid-wrap')
if rot.any():
    rotw=warp(rot)
    if nome=='ondas':
        ondw=warp(rot-(rot>0)*((rot-1)%3))
LS=[('ma','ro',1.15,.62),('ro','sa',.95,.55),('li','ro',.9,.6),('pe','am',.8,.5),('co','sa',.9,.55),('rx','li',1.05,.65)]
def desenha_listras(s):
    tot=sum(a[2]+a[3] for a in LS);r=np.random.default_rng(6)
    for rep in range(int(np.ceil(s.w))):
        x0=rep-.0
        for a,b,l,v in LS:
            w=l/tot;c=x0+w/2+.02;x0+=(l+v)/tot
            if c-w>s.w:continue
            def seg(y0,y1):
                yc=(y0+y1)/2;h=(y1-y0)/2;rr=w*.32
                s.forma(c,yc,max(h,w/2)+.01,lambda x,y:np.hypot(np.maximum(np.abs(x)-w/2+rr,0),np.maximum(np.abs(y)-h+rr,0))<rr,a,b,f=.95,borda=.35)
            if s.modo=='':
                Yq,Xq=np.mgrid[0:N,0:N]/N;d=(Xq+s.wx*.7-c+.5)%1-.5;D=(w/2-np.abs(d))*N;k=.75+1.*(s.n2-.5)+.3*(s.gr-.5)+.35*np.exp(-np.maximum(D,0)/3.4);s.camada((slice(None),slice(None)),np.clip(D/1.7,0,1),a,b,k,np.clip((s.n1-.5)*2+.5,0,1));continue
            fx=1 if s.modo=='-topo' else c/s.w           # à direita as listras descem mais
            y=s.h*(.5*fx**1.3+r.uniform(-.1,.08))*(.8 if s.modo=='-topo' else 1);y=max(y,0);fim=s.h*(.9 if s.modo=='-topo' else .95*np.sqrt(max(0,1-(1-fx)**2)))
            if fx<.1:continue
            if y>.03:seg(-.15,y)
            passo=.17;vao=.03
            while y+vao+passo*.6<fim and passo>.035:
                y+=vao*r.uniform(.8,1.3);h=passo*r.uniform(.75,1.2);seg(y,y+h);y+=h;passo*=.72;vao*=1.75
def desenha_xadrez(s):
    q=6;Yq,Xq=np.mgrid[0:s.H,0:s.W]/N;xw,yw=Xq+s.wx,Yq+s.wy;ci,cj=np.floor(xw*q*2+.5).astype(int),np.floor(yw*q*2+.5).astype(int)
    if s.modo:
        tt=s.t(ci/(q*2),np.maximum(cj,0)/(q*2));per=q*2 if s.modo=='-topo' else 999;u=np.random.default_rng(4).random((80,80))[cj%80,(ci%per)%80];viva=u<np.clip(1-(tt-.2)/.66,0,1)**1.2
    else:viva=np.ones(xw.shape,bool)
    for e,a,b in((xw,'co','sa'),(yw,'ro','li')):
        d=np.abs((e*q)%1-.5);m=(d>.25)&viva;pd=np.pad(m,30,mode='wrap' if s.px else 'edge');D=edt(pd)[30:-30,30:-30];k=.7+.8*(s.n2-.5)+.3*(s.gr-.5)+.35*np.exp(-D/3.4);s.camada((slice(None),slice(None)),np.clip(D/1.7,0,1),a,b,k,s.n1,op=.72)
NOVAS={'codigo','simbolos','janelas','ramos'}
for modo in(sys.argv[2:] or MODOS):
    s=Tela(modo);(trabalho if nome in NOVAS else desenha_motivos if nome=='azulejo' or (modo and nome in('leques','arcos','jardim','ondas')) else desenha_soltas if nome in soltas else desenha_listras if nome=='listras' else desenha_xadrez if nome=='xadrez' else desenha_pecas)(s);s.salva()
