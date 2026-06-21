import random
wybór = input("Wybierz Tryb: ")
próby = 0
if wybór == "Łatwy":
    liczba = random.randint(1, 10)

elif wybór == "Średni":
    liczba = random.randint(1, 100)

elif wybór == "Trudny":
    liczba = random.randint(1, 1000)


while True:

    zgadnij = int(input("Zgadnij liczbę: "))

    if liczba == zgadnij:
        print(f"Wygrałeś, wynik równy jest {liczba}, ilość prób {próby}")
        próby += 1
        break
    elif liczba > zgadnij:
        print("Za mała liczba")
        próby += 1

    elif liczba < zgadnij:
        print("Za duża liczba")
        próby += 1
    if próby == 20:
        print("Przegrałeś")
        break

