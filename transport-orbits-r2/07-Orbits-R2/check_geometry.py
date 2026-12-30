"""Sampled Jacobians in transverse-rotation quotient coordinates.
This floating point experiment assesses conditioning at particular lattices.
It does not certify injectivity. Requires NumPy and SciPy.
"""
import numpy as np
from scipy.linalg import expm,qr
from check_orbits import f,B
import argparse

def tangent_basis(d):
    # Trace-free block matrices with symmetric transverse block.
    basis=[]
    for i in range(1,d):
        for j,k in ((0,i),(i,0)):
            A=np.zeros((d,d))
            A[j,k]=1.
            basis.append(A)
        for j in range(i,d):
            A=np.zeros((d,d))
            if i==j:
                A[0,0]=-1.
            A[i,j]=A[j,i]=1.
            basis.append(A)
    return np.array(basis)

def derivative(x,c):
    def slope(a):
        return np.where(a<1,-5*a*(a+2)*(a-1)**2,0.)
    a=c*np.abs(x)
    h=a<.5
    k=a[h]
    y=a[~h]
    out=np.zeros_like(x)
    out[h]=(-35+93*k*k)*(B(k)+B(2*k))+(15-35*k+31*k**3)*(slope(k)+2*slope(2*k))
    out[~h]=2*B(y)*(slope(y)*y-B(y))/y**3
    return c**3*np.sign(x)*out

def evaluate(P,t,c,dirs=None):
    k=len(P)-1
    r=np.exp(-k*t/2)
    u=np.exp(t)
    h=np.abs(P[0])*c*r < 1
    P=P[:,h]
    x=P[0]*r
    g=np.exp(-u*np.sum(P[1:]**2,axis=0))
    val=f(x,c)
    if dirs is None:
        return val@g
    grad=np.vstack((derivative(x,c)*g*r,-2*u*P[1:]*(g*val)))
    return np.einsum("ij,kij->k",grad@P.T,dirs)

def examine(d,M,c,grid,depth):
    basis=tangent_basis(d)
    m=len(basis)
    Z=np.indices([2*depth+1]*d,dtype=float).reshape((d,-1))-depth
    P=M@Z[:,np.any(Z!=0,axis=0)]
    P=P[:,(np.abs(P[0])<np.exp((d-1)*max(grid)/2)/c+.01)&
         (np.sum(P[1:]**2,axis=0)<90*np.exp(-min(grid)))]
    J=np.array([evaluate(P,t,c,basis) for t in grid])
    chosen=qr(J.T,pivoting=True,mode="economic")[2][:m]
    k=chosen[0]
    h=1e-6
    numerical=np.array([(evaluate(expm(h*A)@P,grid[k],c)
                        -evaluate(expm(-h*A)@P,grid[k],c))/(2*h) for A in basis])
    err=max(abs(numerical-J[k]))/max(1,max(abs(J[k])))
    if err>1e-6: raise ArithmeticError(err)
    s=np.linalg.svd(J[chosen],compute_uv=False)
    return m,err,s[0],s[-1],s[0]/s[-1]

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--seed",type=int,default=173912)
    cli.add_argument("--cases",type=int,default=4)
    args=cli.parse_args()
    rng=np.random.default_rng(args.seed)
    print(vars(args))
    print("d trial width samples derivative-error sigma-max sigma-min condition")
    for d in (2,3,4):
        for case in range(args.cases):
            M=np.linalg.qr(rng.normal(size=(d,d)))[0]@np.diag(np.exp(np.linspace(-.19,.19,d)))
            for width in (.5,1.5):
                grid=np.linspace(-width/2,width/2,101)
                a=examine(d,M,.8,grid,18)
                print(d,case,width,a[0],*["%.5g"%v for v in a[1:]],flush=True)
