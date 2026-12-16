# 10430
A, B, C = map(int, input().split())

a = (A + B) % C
b = ((A % C) + (B % C)) % C
c = (A * B) % C
d = ((A % C) * (B % C)) % C

print(a)
print(b)
print(c)
print(d)


# 27323
A = int(input())
B = int(input())

print(A * B)
