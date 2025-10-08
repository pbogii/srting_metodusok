"""Szó elejének/végének ellenőrzése – email ellenőrzés
Feladat: Kérj be egy email címet a regisztrációhoz, majd ellenőrizd, hogy Gmail-es-e."""

email = input("Add meg az emailed:")

if email.endswith("@gmail.com"):
    print("Ez egy gmail")

else :
    print("Nem email")