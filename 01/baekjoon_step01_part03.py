# 2588
x = int(input())
y = int(input())

y = y % 1000
d100 = y // 100
y = y % 100
d10 = y // 10
y = y % 10
d1 = y // 1

a = x * d1
b = x * d10
c = x * d100
d = a + (b * 10) + (c * 100)

print(a)
print(b)
print(c)
print(d)


# 11382
A, B, C = map(int, input().split())
X = A + B + C
print(X)


# 10171
print("\\    /\\")
print(" )  ( ')")
print("(  /  )")
print(" \\(__)|")


# 10172
print("|\\_/|")
print("|q p|   /}")
print("( 0 )\"\"\"\\")
print("|\"^\"`    |")
print("||_/=\\\\__|")
