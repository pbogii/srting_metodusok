""" Szó cseréje másikra – ételrendelés módosítása
Feladat: A rendelésben az „alma” helyett cseréld „körtére”, ha a boltban nincs alma.
"""

order = input("Give me your order:")

replace = order.replace("alma" , "körte")

print (f"A rendelésed módóstítva lett {replace}")