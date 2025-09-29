import numpy as np

def iter(f,eps,Nmax,x0):
    N = 1
    x1=f(x0)
    print(f'{N}:{x1}')
    while N<Nmax and abs(x1-x0)>=eps:
        N+=1
        x0 = x1
        x1 = f(x0)
        print(f'{N}:{x1}')
    return x1, N

if __name__ == '__main__':
    k = 0
    eps = 1e-5
    x0=-2
    Nmax = 10
    f = lambda x: (3*np.sin(x)+k*x-5)/(2+k)
    iter(f, eps, Nmax, x0)

