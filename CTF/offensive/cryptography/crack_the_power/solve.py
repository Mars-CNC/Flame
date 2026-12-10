import re
 
s = open('message.txt').read()
c = int(re.search(r'c\s*=\s*(\d+)', s).group(1))
e = 20
 
lo, hi = 0, 1 << (c.bit_length() // e + 2)
while lo < hi:
    mid = (lo + hi + 1) // 2
    if mid ** e <= c:
        lo = mid
    else:
        hi = mid - 1

assert lo ** e == c
print(lo.to_bytes((lo.bit_length() + 7) // 8, 'big'))