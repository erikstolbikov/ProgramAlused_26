print("*** Arvu numbrid ***")  # Parandatud jutumärkide viga
print()

while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))  # Lisatud puuduv sulg
        break
    except ValueError:  # Lisatud puuduv koolon
        print("See ei ole täisarv")

if arv == 0:  # = asemel ==, sest võrdleme väärtust
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0  # == asemel =, sest anname muutujale väärtuse
    suurim = 0  # Lisatud suurima numbri leidmiseks
    b = arv

    while b > 0:
        number = b % 10
        summa += number  # =+ asemel +=, et liita numbreid summale
        kogus += 1
        if number > suurim:
            suurim = number  # Uuendame suurimat numbrit
        b = b // 10  # Taandame arvu ühe numbri võrra

    print("Arvus on", kogus, "numbrit")  # Lisatud puuduv koma
    print("Numbrite summa:", summa)
    print("Suurim number:", suurim)
