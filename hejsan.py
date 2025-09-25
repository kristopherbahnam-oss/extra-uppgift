print("Välkommen till ett quiz om programmering!\n")

# Poängräknare
poang = 0

# Fråga 1
print("1. Vem var den första programmeraren?")
print("A) Grace Hopper")
print("B) Ada Lovelace")
print("C) Margaret Hamilton")
svar1 = input("Ditt svar: ")
if svar1.lower() == "ada":
    print("Rätt!\n")
    poang += 1
else:
    print("Fel, rätt svar är B) Ada Lovelace.\n")

# Fråga 2
print("2. Vilken organisation jobbade Margaret Hamilton för?")
print("A) Microsoft")
print("B) NASA")
print("C) Apple")
svar2 = input("Ditt svar: ")
if svar2.lower() == "b":
    print("Rätt!\n")
    poang += 1
else:
    print("Fel, rätt svar är B) NASA.\n")

# Fråga 3
print("3. Vilket programmeringsspråk utvecklade Grace Hopper?")
print("A) Python")
print("B) COBOL")
print("C) Java")
svar3 = input("Ditt svar: ")
if svar3.lower() == "b":
    print("Rätt!\n")
    poang += 1
else:
    print("Fel, rätt svar är B) COBOL.\n")

# Fråga 4
print("4. På vilket årtionde började PC-revolutionen?")
print("A) 1950-talet")
print("B) 1940-talet")
print("C) 2000-talet")
svar4 = input("Ditt svar: ")
if svar4.lower() == "b":
    print("Rätt!\n")
    poang += 1
else:
    print("Fel, rätt svar är B) 1940-talet.\n")

# Resultat
print("Du fick", poang, "av 4 möjliga poäng!")
