import numpy as np

def F(x):
    return 2*x - 3*np.sin(x) + 5

def bisection(l, r, ter):
    count = 0
    while (r - l) >= 2*ter:
        count += 1
        mid = (l + r) / 2
        if F(mid) == 0:
            return mid, count
        elif F(l)*F(mid) < 0:
            r = mid
        else:
            l = mid
    count+=1
    return (l + r)/2, count


ter = 0.5e-5

if __name__ == '__main__':
    res, count = bisection(-2.89,-2.88,ter)
    print(f'root = {res}')
    print(f'N: {count}')
