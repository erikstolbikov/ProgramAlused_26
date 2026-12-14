# TUNNIS TEHTUD ÜLESANDED

# Tervitamise funktsioon
def tervita(nimi):
    return "Tere, " + nimi + "!"


print(tervita("Kasutaja"))
print(tervita("Mari"))


# Kahe arvu summa
def summa(a, b):
    return a + b


print("\n--- Summa ---")
print("Summa:", summa(5, 10))
print("Summa:", summa(20, 30))


# Kahe arvu summa ja korrutis
def summa_ja_korrutis(a, b):
    return a + b, a * b


print("\n--- Summa ja korrutis ---")
s, k = summa_ja_korrutis(5, 10)
print("Summa:", s, "Korrutis:", k)

s, k = summa_ja_korrutis(3, 4)
print("Summa:", s, "Korrutis:", k)


# ÜLESANNE 1. ARITHMETIC

def arithmetic(a, b, tehe):

    if tehe == "+":
        return a + b

    elif tehe == "-":
        return a - b

    elif tehe == "*":
        return a * b

    elif tehe == "/":
        if b == 0:
            return "Nulliga jagada ei saa"
        return a / b

    else:
        return "Tundmatu tehe"


print("\n--- Ülesanne 1. Arithmetic ---")

print(arithmetic(6, 3, "/"))
print(arithmetic(6, 3, "%"))


# ÜLESANNE 2. SQUARE

def square(a):

    perimeter = 4 * a
    area = a * a
    diagonal = round(a * 2 ** 0.5, 2)

    return perimeter, area, diagonal


print("\n--- Ülesanne 2. Square ---")

p, s, d = square(4)
print("Perimeeter:", p, "Pindala:", s, "Diagonaal:", d)

p, s, d = square(6)
print("Perimeeter:", p, "Pindala:", s, "Diagonaal:", d)


# ÜLESANNE 3. SEASON

def season(kuu):

    if kuu == 12 or kuu == 1 or kuu == 2:
        return "Talv"

    elif kuu == 3 or kuu == 4 or kuu == 5:
        return