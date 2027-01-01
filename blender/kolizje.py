# Usuwanie przenikania: bron, przedramiona i dlonie nie moga wchodzic w tulow, glowe, nogi ani w druga reke.
# Kazda kosc ciala dostaje obrys (promien w zaleznosci od kata i wysokosci) policzony z prawdziwej siatki razem ze zbroja.
# Dla kazdej klatki kazdego klipu szukamy najmniejszej poprawki dloni, kierunku broni i lokcia, a potem wygladzamy ja w czasie.
from anims import *
from anims import CYC
NT,DY=24,.03
TULOW=['hips','spine','chest','head']; NOGI=['thighL','thighR','shinL','shinR']; RECE=['uarmL','farmL','uarmR','farmR']
def np4(m): return np.array(m)
class Obrys:
    def __init__(s,v,rest):
        q=np.c_[v,np.ones(len(v))]@np.linalg.inv(np4(rest)).T; q=q[:,:3]; r=np.hypot(q[:,0],q[:,2]); t=((np.arctan2(q[:,2],q[:,0])/(2*math.pi))%1*NT).astype(int)%NT
        s.y0=q[:,1].min(); n=max(1,int(np.ceil((q[:,1].max()-s.y0)/DY))); s.n=n; y=np.clip(((q[:,1]-s.y0)/DY).astype(int),0,n-1); T=np.full((n,NT),np.nan)
        for i in range(n):
            for j in range(NT):
                m=(y==i)&(t==j)
                if m.any(): T[i,j]=np.percentile(r[m],88)
        for i in range(n):
            ok=~np.isnan(T[i])
            if ok.sum()<4: T[i]=0 if not ok.any() else np.nanmin(T[i])*.5; continue
            k=np.where(ok)[0]; T[i]=np.interp(np.arange(NT),np.r_[k-NT,k,k+NT],np.tile(T[i][k],3))
        # pojedyncze kolce, czulki i rogi nie licza sie jako bryla
        G=np.stack([np.roll(T,d,1) for d in(-2,-1,0,1,2)]); med=np.median(G,0); s.T=np.minimum(T,med*1.18+.01)
    def glebokosc(s,M,p,marg):
        """p: Nx3 w swiecie; zwraca glebokosc i kierunek wypchniecia"""
        R=M[:3,:3]; q=(p-M[:3,3])@R; r=np.hypot(q[:,0],q[:,2])+1e-9; a=(np.arctan2(q[:,2],q[:,0])/(2*math.pi)%1)*NT; fy=(q[:,1]-s.y0)/DY-.5; inn=(fy>-.5)&(fy<s.n-.5)
        fy=np.clip(fy,0,s.n-1); i=np.minimum(fy.astype(int),max(s.n-2,0)); u=fy-i; i2=np.minimum(i+1,s.n-1); j=a.astype(int)%NT; w=a-np.floor(a); j2=(j+1)%NT
        rr=(s.T[i,j]*(1-w)+s.T[i,j2]*w)*(1-u)+(s.T[i2,j]*(1-w)+s.T[i2,j2]*w)*u; d=np.where(inn&(rr>.01),rr+marg-r,-1.); n=np.c_[q[:,0]/r,np.zeros(len(r)),q[:,2]/r]@R.T; s.r=r; s.ro=rr+marg; return d,n
def zbierz(parts):
    V={}
    for P in parts:
        for v,f,c,W,mat in P.items:
            ks=list(W); w=np.stack([np.broadcast_to(np.asarray(W[k],float),(len(v),)) for k in ks],1); dom=w.argmax(1)
            for i,k in enumerate(ks):
                m=(dom==i)&(w[:,i]>.4)
                if m.any(): V.setdefault(k,[]).append(v[m])
    return {k:np.concatenate(x) for k,x in V.items()}
def probki(v,n=130):
    if len(v)<=n: return v
    g=np.random.default_rng(3); i=[int(np.argmax(np.linalg.norm(v-v.mean(0),axis=1)))]; d=np.linalg.norm(v-v[i[0]],axis=1); 
    for _ in range(n-1): k=int(d.argmax()); i.append(k); d=np.minimum(d,np.linalg.norm(v-v[k],axis=1))
    return v[i]
class Kolizje:
    def __init__(s,R,parts):
        s.R=R; V=zbierz(parts); s.ob={b:Obrys(V[b],R.rest[b]) for b in TULOW+NOGI+RECE if b in V and len(V[b])>30}
        L=lambda b,n:(np.c_[probki(V[b],n),np.ones(min(n,len(V[b])))]@np.linalg.inv(np4(R.rest[b])).T)[:,:3]
        s.bron=L('weapon',150) if 'weapon' in V else np.zeros((0,3)); s.bronL=L('weaponL',120) if 'weaponL' in V else None
        s.ram={sd:np.concatenate([L('farm'+sd,46),]) for sd in'RL'}; s.dl={sd:L('hand'+sd,24) for sd in'RL'}
        s.slmax=max(0.,-s.bron[:,1].min()-.10) if len(s.bron) and R.D['grip']>.2 else 0.
        if 'chain' in R.D: R.cialo=s.lancuch
    def lancuch(s,W,p,r):
        for _ in range(2):
            q=np.array(p)[None]; best=0; n=None
            for b in TULOW+NOGI:
                if b in s.ob:
                    d,nn=s.ob[b].glebokosc(np4(W[b]),q,r)
                    if d[0]>best: best=d[0]; n=nn[0]
            if n is None: break
            p=p+V(n*best)
        return p
    def wiersze(s,W,P,marg):
        """lista (glebokosc, kierunek, rodzaj, punkt) dla wszystkich par"""
        out=[]; g=P['grip']; hR=np4(W['handR'])[:3,3]; hL=np4(W['handL'])[:3,3]
        def test(M,pts,bones,kind,excl=(),m=marg):
            p=pts@M[:3,:3].T+M[:3,3]; z=np4(s.R.A)[2,:3]*0+np.array((0,0,1.))
            for b in bones:
                if b not in s.ob: continue
                d,n=s.ob[b].glebokosc(np4(W[b]),p,m)
                for c,rad,bb in excl:
                    if b in bb: d=np.where(np.linalg.norm(p-c,axis=1)<rad,-1.,d)
                k=np.where(d>0)[0]
                if not len(k): continue
                r,ro=s.ob[b].r,s.ob[b].ro
                if len(k)>10: k=k[np.argsort(-d[k])[:10]]
                if kind in'wv':   # cala bron wychodzi w jedna strone, inaczej punkty po obu stronach osi znosza sie nawzajem
                    c=(n[k]*r[k,None]).sum(0); l=np.linalg.norm(c)
                    if l>1e-4:
                        m_=c/l; t=(n[k]@m_)*r[k]; w=np.sqrt(np.maximum(t*t+ro[k]**2-r[k]**2,0))-t; out.extend((w[i],m_,kind,p[j]) for i,j in enumerate(k)); continue
                out.extend((d[i],n[i],kind,p[i]) for i in k)
            return p
        arR=['uarmR','farmR']; arL=['uarmL','farmL']
        p=test(np4(W['weapon']),s.bron,TULOW+NOGI+arR+arL,'w',[(hR,.17,arR)]+([(hL,.20,arL)] if g>.5 else []))
        k=np.where(p[:,2]<.012)[0]; k=k[np.argsort(p[k,2])[:6]]; out.extend((.012-p[i,2],np.array((0,0,1.)),'w',p[i]) for i in k)
        if s.bronL is not None: test(np4(W['weaponL']),s.bronL,TULOW+NOGI+arL+arR,'v',[(hL,.17,arL)])
        for sd,kd in(('R','r'),('L','l')):
            other=['farmL','uarmL'] if sd=='R' else []
            test(np4(W['farm'+sd]),s.ram[sd],TULOW,kd,m=.004); test(np4(W['hand'+sd]),s.dl[sd],TULOW+NOGI,kd,m=.004)
        return out
    def krok(s,P,marg=.014):
        W=s.R.pozy(P); rows=s.wiersze(W,P,marg); tot=sum(max(0,r[0]-marg) for r in rows); mx=max([r[0]-marg for r in rows] or [0])
        if not rows: return np.zeros(15),0.,0.
        Ai=np.linalg.inv(np4(s.R.A)); RA=Ai[:3,:3]; loc=lambda p:RA@p+Ai[:3,3]; g=P['grip']>.5
        pos={k:loc(np4(W[k])[:3,3]) for k in('handR','handL','uarmR','uarmL','farmR','farmL')}
        osw=RA@np4(W['weapon'])[:3,1]; J=[];y=[]   # zmienne: dR(3) wR(3) dL(3) wL(3) lokR lokL
        for d,n,k,p in rows:
            n=RA@n; p=loc(p); r=np.zeros(15)
            if k=='w': r[:3]=n; r[3:6]=np.cross(p-pos['handR'],n); r[14]=n@osw if s.slmax>.05 else 0
            elif k=='v': r[6:9]=n; r[9:12]=np.cross(p-pos['handL'],n)
            else:
                sd=k.upper(); sh,el,h=pos['uarm'+sd],pos['farm'+sd],pos['hand'+sd]; t=np.clip(np.dot(p-el,h-el)/max(np.dot(h-el,h-el),1e-6),0,1); o=0 if sd=='R' else 6
                u=(h-sh)/(np.linalg.norm(h-sh)+1e-9); r[12 if sd=='R' else 13]=np.dot(np.cross(u,p-sh),n); c=.45+.55*t
                if sd=='L' and g: q=pos['handL']-pos['handR']; r[:3]=n*c; r[3:6]=np.cross(q,n)*c
                else: r[o:o+3]=n*c
            J.append(r); y.append(d)
        J=np.array(J);y=np.array(y); lam=np.array([.5]*3+[.16]*3+[.5]*3+[.16]*3+[.10]*2+[.12])
        w=np.minimum(1.,y/.03+.3)[:,None]; H=(J*w).T@J+np.diag(lam); x=np.linalg.solve(H,(J*w[:]).T@y); return np.clip(x,-.2,.2),tot,mx
    @staticmethod
    def naloz(P,x):
        if not np.any(x): return P
        o=dict(P); inv=lambda v:(-v[1],-v[0],v[2]); add=lambda a,d:tuple(p+q for p,q in zip(a,inv(d)))
        def obr(v,w):
            a=np.linalg.norm(w)
            if a<1e-6: return v
            q=Q(V(w/a),a)@V((-v[1],-v[0],v[2])); return (-q.y,-q.x,q.z)
        o['hr']=add(P['hr'],x[0:3]); o['hl']=add(P['hl'],x[6:9])
        for k in('wd','wu'): o[k]=obr(P[k],x[3:6]); o[k+'2']=obr(P[k+'2'],x[9:12])
        o['lokR']=P.get('lokR',0)+x[12]; o['lokL']=P.get('lokL',0)+x[13]; o['sl']=x[14]; return o
def gladz(X,cyc,sig):
    k=np.exp(-.5*(np.arange(-4,5)/sig)**2); k/=k.sum(); n=len(X)
    pad=np.concatenate([X[:-1][-4:],X,X[1:][:4]]) if cyc and n>9 else np.concatenate([np.repeat(X[:1],4,0),X,np.repeat(X[-1:],4,0)])
    return np.stack([np.convolve(pad[:,j],k,'valid') for j in range(X.shape[1])],1)
def popraw(R,parts,K,passes=18,cicho=False):
    """zwraca klipy bez przenikania; wypisuje najwieksza glebokosc przed i po"""
    Z=Kolizje(R,parts); O={}; przed=0.; suma=[0.,0.]; naj=[]; H=R.D['sh']/.95; lim=np.array([.40]*3+[1.5]*3+[.40]*3+[1.5]*3+[1.2]*2+[Z.slmax])
    def licz(Ps,cyc,ile):
        X=np.zeros((len(Ps),15)); R.sim=None; R.fresh=True; best=None; start=None
        for it in range(ile):
            S=np.zeros_like(X); tt=0;mm=0
            for f,P in enumerate(Ps): S[f],t,m=Z.krok(Z.naloz(P,X[f])); tt+=t; mm=max(mm,m); R.fresh=False
            if it==0: start=(tt,mm)
            if best is None or tt<best[0]: best=(tt,X.copy(),mm)
            if tt<1e-4: break
            Y=gladz(X+S,cyc,1.0 if it<ile-3 else .6); X=np.clip(Y,-lim,lim); X[:,14]=np.maximum(X[:,14],0)
        return best,start
    def puszczona(Ps,cyc):   # drugi uchwyt puszcza drzewce w srodku ciosu: duza bron prowadzi wtedy jedna reka
        o=[]; N=len(Ps)-1
        for f,P in enumerate(Ps): k=1. if cyc else float(smooth(0,4,min(f,N-f))); o.append({**P,'grip':P['grip']*(1-k),'hl':lerp(P['hl'],(.16*H,-.50*H,.86*H),k)})
        return o
    for n,(at,N) in K.items():
        Ps=[at(f) for f in range(N+1)]; cyc=n in CYC; best,start=licz(Ps,cyc,passes); przed=max(przed,start[1]); suma[0]+=start[0]
        if best[0]>.02*N and max(P['grip'] for P in Ps)>.5 and n not in('idle','guard','idle_m','guard_m','walk','walk_m','side','block'):
            P2=puszczona(Ps,cyc); b2,_=licz(P2,cyc,passes)
            if b2[0]<best[0]*.7: Ps,best=P2,b2
        suma[1]+=best[0]; naj.append((round(best[2]*100,1),n)); B=best[1]
        def nowe(f,Ps=Ps,B=B,N=N,cyc=cyc):
            i=int(f%N if cyc and N else min(max(f,0),N)); return Z.naloz(Ps[i],B[i])
        O[n]=(nowe,N)
    naj.sort(reverse=True)
    if not cicho: print(f'{R.name}: przenikanie max {przed*100:.1f} -> {naj[0][0]} cm, suma {suma[0]:.1f} -> {suma[1]:.1f}, najgorsze {naj[:4]}',flush=True)
    R.sim=None; R.fresh=True; return O
