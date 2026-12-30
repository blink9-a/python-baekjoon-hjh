# 15894
A = int(input())
X = A * 4
print(X)


# 10101
A = int(input())
B = int(input())
C = int(input())

if A == B == C == 60:
    print('Equilateral')
elif A + B + C == 180 and (A == B or B == C or A == C):
    print('Isosceles')
elif A + B + C == 180 and (A != B and B != C and A != C):
    print('Scalene')
elif A + B + C != 180:
    print('Error')


# 1330
A, B = map(int, input().split())

if A > B:
    print('>')
elif A < B:
    print('<')
elif A == B:
    print('==')


# 9498
A = int(input())

if 90 <= A <= 100:
    print('A')
elif 80 <= A <= 89:
    print('B')
elif 70 <= A <= 79:
    print('C')
elif 60 <= A <= 69:
    print('D')
else:
    print('F')


# 2753
A = int(input())

if A % 4 == 0 and (A % 100 != 0 or A % 400 == 0):
    print(1)
else:
    print(0)
