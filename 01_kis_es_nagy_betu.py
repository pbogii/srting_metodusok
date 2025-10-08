""" Kis- és nagybetűssé alakítás – névformázás
Feladat: Kérj be egy felhasználónevet a regisztrációhoz, majd jelenítsd
 meg háromféleképpen:
nagybetűs (pl. címkén vagy azonosítóban),


kisbetűs (pl. email összehasonlításhoz),


csak az első betű nagy (személyes üdvözlésnél).
"""

user = input("Please give me your username: ")

first_cap = user.capitalize()

all_low = user.lower()

all_cap = user.upper()

print(f"{all_cap} ")
print(f"{all_low} ")
print(f"{first_cap} ")