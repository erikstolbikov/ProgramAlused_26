from random import *
N=0
õige=0
while True:
    try:
        raskus=int(input("""                
Tere!
Vali raskusaste (1-3):
1. lihtsamad tehted, väiksemad arvud (nt 1–10)              
2. keskmine raskusaste (nt 1–50)
3. keerulisemad tehted ja suuremad arvud (nt 1–100)
Teie raskus on: """))

        if 0 < raskus < 4: break
        else: print("raskus ei leidnud, meil on ainult 1-3 tased")
    except: print("palun sissesta andmed ainult täisarvudega")    
while True:
    try:
        naidet=int(input("Mitu näidet soovid lahendada? (minimum 1) "))
        if naidet > 0: break
        else: print("Peab lahendama rohkem kui 0 näidet")
    except: print("sissesta ainult täisarvud")
print(f"Teie on {naidet} naide, jagamisel ümarda arv kahe kümnendkoha täpsusega (või vähem, kui vastus on täpne)")

print()
while N < naidet:
    tegevus=choice(["+", "-", "*", "/", "**"])
    if raskus == 1:
        a,b=randint(1,10),randint(1,10)
    elif raskus ==2:
        a,b=randint(1,50),randint(1,50)
    else: 
        a,b=randint(1,100),randint(1,100)
    if tegevus == "**":
        b=randint(1,3)
    naide_vastus=eval(f"{a}{tegevus}{b}")
    if tegevus == "/":
        naide_vastus=round(naide_vastus,2)

    while True:
        try:
            vastus=float(input(f"{N+1}.näide: {a} {tegevus} {b} = "))   
            break
        except: print("sissesta ainult avrud")
    if vastus == naide_vastus:
        print("Õige!")
        õige+=1