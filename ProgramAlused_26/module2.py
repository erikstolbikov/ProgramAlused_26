count = 0
for i in range(15):
    x = float(input("Arv: "))
    if x == int(x):
        count += 1
print(count)


A = int(input("A: "))
s = 0
for i in range(1, A + 1):
    s += i
print(s)


p = 1
for i in range(8):
    x = float(input("Arv: "))
    if x > 0:
        p *= x
print(p)


for i in range(10, 21):
    print(i ** 2)


N = int(input("N: "))
s = 0
for i in range(N):
    x = float(input("Arv: "))
    if x < 0:
        s += x
print(s)


N = int(input("N: "))
pos = 0
neg = 0
null = 0

for i in range(N):
    x = float(input("Arv: "))
    if x > 0:
        pos += 1
    elif x < 0:
        neg += 1
    else:
        null += 1

print("Positiivseid:", pos)
print("Negatiivseid:", neg)
print("Nulle:", null)


A = int(input("A: "))
B = int(input("B: "))
K = int(input("K: "))

for i in range(A, B + 1):
    if i % K == 0:
        print(i)


for i in range(1, 21):
    print(i, "tolli =", i * 2.5, "cm")


S = float(input("Summa: "))
N = int(input("Aastad: "))

for i in range(N):
    S *= 1.03

print(round(S, 2))


for i in range(10):
    a = float(input("Esimene arv: "))
    b = float(input("Teine arv: "))
    print(max(a, b))


import random
K = random.randint(1, 9)
p = 1

for i in range(11, 100, 2):
    if i % K == 0:
        p *= i

print("Juhuarv:", K)
print("Korrutis:", p)


N = int(input("Niidukite arv: "))
m = float(input("Esimese tunnid: "))
s = 0

for i in range(N):
    s += m + i / 6

print(s)


count = 0
s = 0

for i in range(100, 1001):
    if i % 7 == 0:
        print(i)
        count += 1
        s += i

print("Arv:", count)
print("Summa:", s)


import random
N = random.randint(1, 10)
p = 1

for i in range(1, N + 1):
    p *= i

print("N =", N)
print("Korrutis:", p)


for i in range(10):
    for j in range(10):
        print(j, end=" ")
    print()


for i in range(9):
    for j in range(9):
        if i == j:
            print(i + 1, end=" ")
        else:
            print(0, end=" ")
    print()


N = int(input("Arv: "))

for i in range(1, 10):
    print(N, "*", i, "=", N * i)


for i in range(20, 51):
    if i % 3 == 0 and i % 5 != 0:
        print(i)


for i in range(35, 88):
    if i % 7 in (1, 2, 5):
        print(i)


s = 0

for i in range(1, 51):
    if i % 5 == 0 or i % 7 == 0:
        s += i

print(s)


for i in range(10):
    x = float(input("Arv: "))
    print(abs(x))


s = 0

for i in range(100, 201):
    if i % 17 == 0:
        s += i

print(s)


N = int(input("Punktide arv: "))
a = float(input("Keskpunkt x: "))
b = float(input("Keskpunkt y: "))
R = float(input("Raadius: "))
count = 0

for i in range(N):
    x = float(input("x: "))
    y = float(input("y: "))

    if (x-a)**2 + (y-b)**2 <= R**2:
        count += 1

print("Punkte ringis:", count)


N = int(input("Õpilaste arv: "))
s = 0

for i in range(N):
    x = float(input("Pikkus: "))
    s += x

print("Keskmine:", s / N)


N = int(input("N: "))
count = 0

for i in range(1, N + 1):
    if i % 2 != 0 and i % 3 != 0 and i % 5 != 0:
        count += 1

print(count)
