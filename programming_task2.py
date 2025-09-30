import numpy as np

def iter(f,eps,Nmax,x0):
    N = 1
    x1=f(x0)
    while N<Nmax and abs(x1-x0)>=eps:
        N+=1
        x2 = f(x1)
        if N%40==0:
            print(f'{N}:{(x2-x1)/(x1-x0)}')
        x0 = x1
        x1 = x2
    return x1, N

if __name__ == '__main__':
    eps = 1e-5
    x0=4.5
    Nmax = 1000
    f = lambda x: 0.05*(-x**3+(8.5)*x**2+8)
    x1, N = iter(f, eps, Nmax, x0)

