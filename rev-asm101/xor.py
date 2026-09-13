def rol(x, y):
  return ((x << y) | (x >> (32 - y))) & 0xFFFFFFFF

def ror(x, y):
    return ((x >> y) | (x << (32 - y))) & 0xffffffff

key = 0xA5A5F00D
key = (key + 0x6D2B79F5) & 0xFFFFFFFF
key = key ^ ror( 0x2DB9FFD8, 3)
key = (key + 0x6D2B79F5) & 0xFFFFFFFF
key = key ^ ror(0x61A5876C,3)
key = (key + 0x6D2B79F5) & 0xFFFFFFFF
key = key ^ ror(0xE973C190, 3)
key = (key + 0x6D2B79F5) & 0xFFFFFFFF
key = key ^ ror(0xA79EBD1F,3)
key = (key + 0x6D2B79F5) & 0xFFFFFFFF
key = key ^ror(0x984A61DC, 3)
key = (key + 0x6D2B79F5) & 0xFFFFFFFF
key = key ^ror(0xA1DE2F85,3)
key = (key + 0x6D2B79F5) & 0xFFFFFFFF
key = key ^ror(0x6E1CED6C,3)
key = (key + 0x6D2B79F5) & 0xFFFFFFFF
key = key ^ror(0x7E7957EC,3)
key = (key + 0x6D2B79F5) & 0xFFFFFFFF
key = key ^ror(0xF7D801A2,3)

target = 0x0C4B6704

ecx = rol(key , 1)
target = (target - ecx) & 0xFFFFFFFF
target = target ^ ( target >> 13)
target = (target - 0x85EBCA6B) & 0xFFFFFFFF
target = rol(target, 5)
target = target ^ key

result = target.to_bytes(4,"little")
print (result)

#KCSC{f926b3e222d7afee57071b2256839701}