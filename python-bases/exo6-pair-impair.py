#ce code permet de determiner si un nombre est pair ou impair avec %
nombre = int(input("Entre un nombre : "))

if nombre % 2 == 0:
    print(f"{nombre} est un nombre pair.")
else:
    print(f"{nombre} est un nombre impair")
