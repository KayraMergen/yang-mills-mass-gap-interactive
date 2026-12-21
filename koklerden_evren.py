"""KTO | Köklerden bir model evrene. Python 3.10+ ve NumPy.
python koklerden_evren.py
İlk iki sınama tam sayı ve kesir kullanır. Spektrum ve dalga çift duyarlıklıdır.
Virasoro ve orbifold teoremleri yeniden ispatlanmıyor. Hazır girdiler notta.
"""
import itertools as it
from collections import Counter
from fractions import Fraction as F
from math import factorial
import numpy as np

if not __debug__:
    raise RuntimeError("Denetimler için -O seçeneğini kaldırın.")


def glue():
    """Normal biçimdeki 2^10 olasılığın hepsini dene."""
    pairs = list(it.combinations(range(1,6),2))
    good = []
    for signs in it.product((-1,1),repeat=10):
        P = np.ones((6,6),dtype=np.int64)
        np.fill_diagonal(P,0)
        for (i,j),v in zip(pairs,signs):
            P[i,j]=P[j,i]=v
        if np.array_equal(P@P.T,5*np.eye(6,dtype=np.int64)):
            good.append(P)
    assert len(good)==12
    X=np.array(list(it.product(range(3),repeat=6)),dtype=np.int64)
    for P in good:
        C=np.column_stack((X,(X@P)%3))
        count=Counter(np.count_nonzero(C,axis=1).tolist())
        assert count=={0:1,6:264,9:440,12:24}
    print("Normal biçimler",len(good),"/",2**10,"  ağırlıklar",dict(sorted(count.items())))
    print("Tüm üçlü matrisler içinde",F(factorial(6)*2**10*len(good),3**36))
    return count


def local(c,k):
    """A2 bloğu. 3x=(p,q) için 9||x||²=2(p²+q²−pq).
    c glue harfi, k Weyl kayması. c(2,1)/3 ve k(1,1)/3.
    Toplam norm en çok 4 ise |p|,|q|<=4, ±5 sınırı yeterlidir.
    """
    out=Counter()
    for p,q in it.product(range(-5,6),repeat=2):
        if (p-k-2*c)%3 or (q-k-c)%3:
            continue
        dist=2*(p*p+q*q-p*q)
        if dist<=36:
            out[dist,((p+q-2*k)//3)%3]+=1
    return out


def conv(A,B):
    R=Counter()
    for (m,s),n in A.items():
        for (d,h),v in B.items():
            if m+d<=36:
                R[m+d,(s+h)%3]+=n*v
    return R


def shells(weights):
    """Birleşik örgünün ilk iki katmanını blok çarpımıyla sayar."""
    parts=[]
    for k in range(3):
        z,b=local(0,k),local(1,k)
        assert b==local(2,k)  # iki koordinatı değiştir
        total=Counter()
        for weight,copies in weights.items():
            poly=Counter({(0,0):1})
            for i in range(12):
                poly=conv(poly,b if i<weight else z)
            for key,n in poly.items():
                total[key]+=n*copies
        if k==0:
            raw=[sum(total[9*d,j] for j in range(3)) for d in (0,2,4)]
            print("Niemeier (0,2,4)",raw)
            assert raw==[1,72,194832]
        part=[total[9*d,(-k)%3] for d in (0,2,4)]
        assert all(m in (0,18,36) for m,s in total if (s+k)%3==0)
        parts.append(part)
    print("Leech (0,2,4) üç yan sınıf",parts)
    assert parts==[[1,0,65340],[0,0,65610],[0,0,65610]]
    dim=24*25//2+sum(p[2] for p in parts)//2+24*2**12
    assert dim==196884
    assert 2+3*196883+2*21296876+842609326+19360062527==20245856256
    print("Virasoro vakum merkezi terimleri",end=" ")
    for n in range(2,25):
        v=12*sum(j*(n-j) for j in range(1,n))
        assert v==24*(n**3-n)//12
        if n<=5: print(v,end=" ")
    print()


def verify_metric():
    J=np.ones((3,3),dtype=int)
    G=7*np.eye(3,dtype=int)-2*J
    assert np.array_equal(G@(np.eye(3,dtype=int)+2*J),7*np.eye(3))
    B=np.array([[2*np.cos(2*np.pi*i*j/7) for j in (1,2,3)] for i in (1,2,3)])
    assert np.allclose(B.T@B,G)
    assert np.allclose(B@(np.eye(3)+2*J)@B.T,7*np.eye(3))
    print("G =",G.tolist()," det =",round(np.linalg.det(G)))


I=np.eye(3,dtype=complex)
z=np.exp(2j*np.pi/7)
# X özbazında v_1/sqrt(60) ve D. Önceki hesap: virasoro7.py.
u=np.sqrt([30/75,41/75,4/75])
D=np.diag([1,z,z**4])
axes=np.stack([u,D@u,D@D@u])
projs=[np.outer(v,v.conj()) for v in axes]
S=((1,0,0),(0,1,0),(0,0,1),(1,1,1))
W=(1,1,1,2)


def links(k,kind="full"):
    """Eşlenik, düz veya tek eksenli kontrol."""
    a=2*np.pi/(7*k)
    if kind=="flat": return [I]*4
    P=projs if kind=="full" else [projs[0]]*3
    A=[np.exp(1j*a)*(I+(np.exp(-3j*a)-1)*p) for p in P]
    return A+[A[0]@A[1]@A[2]]


def comm(A,B):
    return A@B@A.conj().T@B.conj().T


def rigorous_certificate():
    # t=2cos(2pi/7); determinant of the three axis Gram matrices by Vandermonde.
    lo=F(1246979603717467,10**15)
    hi=lo+F(1,10**15)
    f=lambda t:t**3+t*t-2*t-1
    assert 1<lo<hi and f(lo)<0<f(hi)
    xlo=(2881+946*lo-284*hi**2)/5625
    xhi=(2881+946*hi-284*lo**2)/5625
    assert 0<xlo<xhi<1
    # pair differences of eigenvalues 1,z,z^4 give distances squared
    # 2-t, 1+t+t², 1+t+t²
    detlo=F(30*41*4,75**3)*(2-hi)*(1+lo+lo**2)**2
    bmin=(1+lo+lo**2)**2*xlo*(1-xhi)
    s2max=1-detlo/(1-xlo)**2
    assert s2max<F(1,20)**2 and bmin>F(33,10)
    assert bmin*F(19,20)>3
    print("Kesin belge: kappa > 3.")


def curvature():
    L=links(1)
    C=[comm(L[i],L[i+1]) for i in (0,1)]
    M=sum((I-c).conj().T@(I-c) for c in C)
    kap=np.linalg.eigvalsh(M)[0]
    print("kappa",kap,"kappa/112",kap/112,"Wilson izi/3",np.trace(C[0]).real/3)
    for k in (1,2,4,8,16,64):
        tiles=links(k)
        for j in range(3):
            assert np.allclose(np.linalg.matrix_power(tiles[j],k),L[j])
            assert np.allclose(np.linalg.matrix_power(tiles[j],7*k),I)
            assert np.allclose(np.linalg.det(tiles[j]),1)
    return kap


def lowest(m,k,L=4,kind="full"):
    """Bütün sonlu Fourier noktalarında 3x3 Hermit blokların minimumu."""
    n=m*L
    A=links(k,kind)
    phases=np.exp(2j*np.pi*np.arange(n)/n)
    y,t=np.meshgrid(phases,phases,indexing="ij")
    def part(v,R):
        M=v[...,None,None]*R
        return 2*I-M-M.conj().swapaxes(-1,-2)
    yz=part(y,A[1])+part(t,A[2])
    best=np.inf
    for x in phases:
        H=yz+part(x,A[0])+2*part(x*y*t,A[3])
        best=min(best,np.linalg.eigvalsh(H)[:,:,0].min())
    return best*m*m/7


def action(psi,A):
    """Boyutsuz a² H. Periyodik 3-kafeste üç bileşenli alan."""
    out=0*psi
    for s,w,R in zip(S,W,A):
        plus=np.roll(psi,tuple(-v for v in s),axis=(0,1,2))@R.T
        minus=np.roll(psi,s,axis=(0,1,2))@R.conj()
        out+=w*(2*psi-plus-minus)/7
    return out


def wave():
    A=links(2)
    rng=np.random.default_rng(29)
    x=rng.normal(size=(8,8,8,3))+1j*rng.normal(size=(8,8,8,3))
    x/=np.linalg.norm(x)
    y=x.copy()
    energies=[]
    for _ in range(101):
        v=action(y,A)
        energies.append((np.vdot(y-x,y-x)+np.vdot(x,v)).real/2)
        x,y=y,2*y-x-v
    print("Dalga enerjisinin göreli sapması",np.ptp(energies)/energies[0])
    assert np.ptp(energies)<1e-11 and min(energies)>0


def continuum():
    # L=4 torus. Outside this cube the independent direction bound > 1.
    modes=[]
    for p in it.product(range(-2,3),repeat=3):
        B=[2*np.pi/7*(I-3*P)+np.pi*j/2*I for P,j in zip(projs,p)]
        block=(sum(A@A for A in B)+2*sum(B)@sum(B))/7
        modes.append((np.linalg.eigvalsh(block)[0],p))
    val,p=min(modes)
    exclusion=(3*np.pi/2-4*np.pi/7)**2/7
    assert val<exclusion and abs(val-.4249264816949)<1e-10
    print("L=4 sürekli limit, kare frekans ve mod",val,p)
    for k in (1,2,4,8):
        L=links(k)
        for R in L:
            assert np.allclose(R.conj().T@R,I) and np.allclose(np.linalg.det(R),1)


def noisy_test():
    """Bağlantılara statik ağırlıklar ve köşelere bağımsız SU(3) bazları ekle."""
    rng=np.random.default_rng(1207)
    m=2
    n=4*m
    shape=(n,n,n)
    uniform=links(m)
    def rand_c(d):
        return rng.normal(size=d)+1j*rng.normal(size=d)
    K=np.linalg.qr(rand_c(shape+(3,3)))[0]
    K[...,0]*=np.linalg.det(K).conj()[...,None]
    assert np.allclose(np.linalg.det(K),1)
    def shift(x,s,sign):
        return np.roll(x,tuple(sign*j for j in s),axis=(0,1,2))
    def apply(A,x):
        return (A@x[...,None])[...,0]
    def star(A):
        return A.conj().swapaxes(-1,-2)
    U=[K@R@star(shift(K,s,-1)) for s,R in zip(S,uniform)]
    weights=[w*rng.uniform(.75,1.25,size=shape+(1,)) for w in W]
    def op(x,connections):
        out=0*x
        for s,A,w in zip(S,connections,weights):
            diff=w*(x-apply(A,shift(x,s,-1)))
            out+=diff-shift(apply(star(A),diff),s,1)
        return out/7
    x=rand_c(shape+(3,))
    x/=np.linalg.norm(x)
    err=np.linalg.norm(op(apply(K,x),U)-apply(K,op(x,uniform)))
    assert err<1.e-12
    ref=np.vdot(x,action(x,uniform)).real
    val=np.vdot(x,op(x,uniform)).real
    assert .75*ref<=val<=1.25*ref
    y=x.copy()
    ener=[]
    for _ in range(101):
        q=op(y,uniform)
        ener.append((np.vdot(y-x,y-x)+np.vdot(x,q)).real/2)
        x,y=y,2*y-x-q
    rel=np.ptp(ener)/ener[0]
    assert rel<1.e-11
    print("Rastgele ağırlıklar | baz uyumu hatası",err,"enerji sapması",rel)


def finite():
    """İki sonlu kesitte tersinir, yalnız tamsayı kullanan yineleme.
    Matrislerin yuvarlanması ve dış referansın hesabı ayrı işlemlerdir.
    """
    A=links(2)
    B=2**24
    M=2**30+1
    def table(R):
        block=np.block([[R.real,-R.imag],[R.imag,R.real]])
        return np.rint(B*block).astype(np.int64)
    tables=list(map(table,A))
    assert max(abs(x).max() for x in tables)<=B
    assert (4+60)*B*(M//2)+7*B<2**63
    def force(y):
        raw=4*B*y
        for s,w,T in zip(S,W,tables):
            plus=np.roll(y,tuple(-v for v in s),axis=(0,1,2))@T.T
            minus=np.roll(y,s,axis=(0,1,2))@T
            raw+=w*(plus+minus)
        return (raw+7*B//2)//(7*B)
    def center(v):
        return (v+M//2)%M-M//2
    def lift(z):
        return (z[...,:3]+1j*z[...,3:])/B
    x=np.zeros((8,8,8,6),dtype=np.int64)
    x[4,4,4,0]=B
    y=x.copy()
    start=x.copy()
    u,v=lift(x),lift(y)
    maxerr=0.
    for i in range(100):
        t=force(y)-x
        assert np.array_equal(center(t),t)
        x,y=y,center(t)
        u,v=v,2*v-u-action(v,A)
        maxerr=max(maxerr,np.linalg.norm(lift(y)-v))
    for _ in range(100):
        x,y=center(force(x)-y),x
    assert np.array_equal(x,start) and np.array_equal(y,start)
    assert maxerr<1.e-3
    print("Sonlu durumlar | 100 ileri + 100 geri tam eşit. En büyük L2 farkı",maxerr)
    rng=np.random.default_rng(85)
    x,y=(rng.integers(-M//2+1,M//2+1,size=start.shape,dtype=np.int64) for _ in range(2))
    assert np.array_equal(center(force(y)-center(force(y)-x)),x)


def main():
    shells(glue())
    verify_metric()
    rigorous_certificate()
    kap=curvature()
    print("L=4, boyutsuz uzunluk birimi 1; lambda_min(H)")
    print("m  k=1           k=m            k=m*m")
    for m in (1,2,4,8,16):
        row=[]
        for k in (1,m,m*m):
            val=lowest(m,k)
            assert kap/112*(m/k)**2-1e-10<=val<=3*(4*np.pi/7)**2*(m/k)**2+1e-10
            row.append(val)
        print(f"{m:2}",*(f"{x:13.9f}" for x in row))
    assert abs(lowest(3,3,kind="flat"))<1e-10
    assert abs(lowest(1,1,L=7,kind="parallel"))<1e-10
    continuum()
    wave()
    noisy_test()
    finite()
    print("Tüm denetimler geçti.")


if __name__=="__main__":
    main()
