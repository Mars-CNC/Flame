import math, re
 
t = open('output.txt').read()
n = int(re.search(r'n = (\w+)', t).group(1), 16)
c = int(re.search(r'c = (\w+)', t).group(1), 16)
e = 0x10001
 
# sieve of primes up to B
B = 1 << 19
sieve = bytearray([1]) * B
sieve[0] = sieve[1] = 0
for i in range(2, int(B ** .5) + 1):
    if sieve[i]:
        sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
primes = [i for i in range(B) if sieve[i]]
 
# Pollard p-1, gcd after every prime
a, p = 2, None
for l in primes:
    pl = l
    while pl * l <= B:          # largest power of l up to B
        pl *= l
    a = pow(a, pl, n)
    g = math.gcd(a - 1, n)
    if g == n:
        print("both factors fell at once at", l)
        break
    if g > 1:
        p = g
        print("found at", l)
        break
 
q = n // p
d = pow(e, -1, math.lcm(p - 1, q - 1))
m = pow(c, d, n)
print(m.to_bytes((m.bit_length() + 7) // 8, 'big'))