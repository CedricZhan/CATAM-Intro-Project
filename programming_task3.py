import numpy as np

def iter(f,eps,Nmax,x0):
    N = 1
    x1=f(x0)
    while N<Nmax and abs(x1-x0)>=eps:
        N+=1
        x2 = f(x1)
        print(f'{N}:{(x2-x1)/(x1-x0)}')
        x0 = x1
        x1 = x2
    return x1, N

f4 = lambda x: x-(2*x-3*np.sin(x)+5)/(2-3*np.cos(x))
f5 = lambda x: x-(x**3-8.5*x**2+20*x-8)/(3*x**2-17*x+20)

if __name__ == '__main__':
    eps = 1e-5
    x0=3
    Nmax = 10
    x1, N = iter(f5, eps, Nmax, x0)