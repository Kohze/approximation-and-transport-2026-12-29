"""Two-amplitude statistic from direct inversion and from a frequency lattice.
NumPy and SciPy, floating-point illustration. Two independent Bernoulli(1/3).
"""
import argparse
import math
import numpy as np
from scipy.special import ndtri,ndtr
from scipy.fft import rfft,irfft,next_fast_len
p=1/3
pi=math.pi
b=2*pi*math.sqrt(p*(1-p))
rho=(1+math.sqrt(5))/2

def B(t):
    x=np.abs(t)
    return np.maximum(1-x,0)**3*(1+3*x+x*x)

def f(x,c):
    # Stable first-coordinate kernel even at x=0.
    z=np.abs(c*x)
    small=z<.5
    val=np.zeros_like(z)
    a=z[small]
    val[small]=c*c*(15-35*a+31*a**3)*(B(a)+B(2*a))
    val[~small]=(B(z[~small])/x[~small])**2
    return val

def predicted(n,c,r):
    # Cut the transverse Gaussian at 10 and enumerate all candidates.
    d=math.hypot(1,r)
    radius=(math.sqrt(n)/c+10/math.sqrt(n))/b
    j=np.arange(-math.ceil(radius),math.ceil(radius)+1)
    i,j=np.meshgrid(j,j)
    x=b*(i+r*j)/(d*math.sqrt(n))
    y=b*(j-r*i)*math.sqrt(n)/d
    keep=((i!=0)|(j!=0))&(np.abs(x)<=1/c)&(np.abs(y)<=10)
    return np.sum(f(x[keep],c)*np.exp(-y[keep]**2))

def costs(n,c,r,M,extra):
    # Work on [-M,M) and integrate only on [-M/2,M/2).
    # F(x)-Phi(x) follows from the real and imaginary parts of the CF.
    K=math.ceil(M*n/(pi*c))
    N=4*next_fast_len(math.ceil(extra*K/2))
    t=np.arange(1,K)*(pi/M)
    w=t/math.sqrt(n*p*(1-p)*(1+r*r))
    def logs(w):
        return np.log1p(p*np.expm1(1j*w))-1j*p*w
    lp=n*(logs(w)+logs(r*w))
    out=[]
    j=np.arange(-N//4,N//4)
    x=j*(2*M/N)
    for a in (c,2*c):
        z=t*a/n
        corr=np.exp(lp)*B(z)-np.exp(-.5*t*t)
        low=(t<5)&(z<1)
        u=z[low]
        corr[low]=np.exp(-.5*t[low]**2)*(
            np.expm1(lp[low]+.5*t[low]**2)*B(u)+u**2*(-5+5*u-u**3))
        v=np.zeros(N//2+1,dtype=complex)
        # irfft uses the positive sign, so conjugate the inverse coefficients.
        v[1:K]=np.conj(1j*corr/(2*pi*np.arange(1,K)))
        dy=irfft(v,n=N,norm="forward")[j]
        q=ndtr(-np.abs(x))+np.where(x<0,dy,-dy)
        z=ndtri(np.clip(q,0,1))
        g=np.exp(-z*z/2)/math.sqrt(2*pi)
        integral=np.sum(g,dtype=np.longdouble)*(2*M)/N
        out.append(float((2-2*integral)*(n*n)+10*a*a))
    return out

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--powers",type=int,nargs="+",default=[5,6,7,8,9,10,11])
    cli.add_argument("--c",type=float,default=.2)
    args=cli.parse_args()
    print(vars(args))
    print("r n scaled_post_c scaled_post_2c response_coarse response_fine prediction grid_diff rel_error")
    for r in (rho,math.sqrt(2),1.50001,0.0):
        for k in args.powers:
            n=2**k
            a1,a2=costs(n,args.c,r,64,5)
            b1,b2=costs(n,args.c,r,128,7)
            pred=predicted(n,args.c,r)
            first=a1-a2
            second=b1-b2
            print("%.9g"%r,n,*["%.10g"%z for z in (b1,b2,first,second,pred,abs(second-first),
                   abs(second/pred-1))],flush=True)
