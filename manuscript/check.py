"""Exact rational enclosures and ordinary continued-fraction truncations."""
from fractions import Fraction as F
from math import floor, isqrt

def ordinary(u, v, n, depth):
    p, q = u*(n+depth)+v, 1
    for j in reversed(range(n, n+depth)):
        p, q = (u*j+v)*p+j*j*q, p
    return F(p, q)

def bounds(u, v, n):
    scale = 10**35
    r = isqrt((u*u+4)*scale**2)
    lo, hi = F(r, scale), F(r+1, scale)
    a = (u+lo)/2
    b = 1/a
    c, C = sorted((1+(u+2*v)/d)/2 for d in (lo,hi))
    # L = a(n-1+c), increasing in each positive factor.
    return a*(n-1+c), (u+hi)/2*(n-1+C), C*C/(a*(n+c)), b

count = 0
for u in range(1, 17):
    for v in range(-u, 1):
        for n in range(1, 129):
            l, h, e, b = bounds(u,v,n)
            k = floor(l)
            assert k <= l <= h < h+e < k+1
            for depth in (48,49):
                assert floor(ordinary(u,v,n,depth)) == k
            count += 1
print(count, "intervals and", 2*count, "ordinary truncations agree")
l,h,e,b = bounds(1,-1,137)
t = ordinary(1,-1,137,64)
error = 201*b**64
assert floor(l+F(1,2)) == floor(h+F(1,2)) == 220
assert floor(t-error+F(1,2)) == floor(t+error+F(1,2)) == 221
print("Nearest integers for u=1, v=-1, n=137 are 220 and 221")
