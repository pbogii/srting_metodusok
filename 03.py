"""Szó keresése a szövegben – tartalom ellenőrzés
Feladat: Kérj be egy bejegyzést a közösségi oldalra, majd ellenőrizd, hogy szerepel-e benne a „Python” szó.
"""

bejegyzes = input("Kérlek adj meg egy bejegyzést: ")

count = bejegyzes.count("Python")

if count > 0 :
    print ("Szerepel")

else :
    print("Nem szerepel")

print(f"{count} darabszor")