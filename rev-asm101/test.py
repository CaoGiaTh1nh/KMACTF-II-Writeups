def rol(x, n):
    return ((x << n) | (x >> (32 - n))) & 0xffffffff

def ror(x, n):
    return ((x >> n) | (x << (32 - n))) & 0xffffffff

key = 0xA5A5F00D
x = 0x2DB9FFD8
x -= ror(key, 11)
x &= 0xffffffff
x ^= x >> 16
x -= 0x9E3779B9
x &= 0xffffffff
x = rol(x, 7)
x ^= key
print(x.to_bytes(4, "little"))