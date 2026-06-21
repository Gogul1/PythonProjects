import random
import os

imie = input("Wybierz Swoje Imię: ")

bohater = {"Nazwa": imie, "HP": 30, "Atak": 5} 

print(bohater)

potwory = {
    "Ogr": {"HP": 15, "Atak": 2.5},
    "Szlam": {"HP": 1, "Atak": 15},
    "Nieumarlak": {"HP": 11, "Atak": 5},
    "Duch": {"HP": 25, "Atak": 4},
}

nagrody = ["Potka_Regeneracji", "Potka_Siły"]

skarb = random.choice(nagrody)

wyjscie = "Wyjscie"

pokoje = {
    "Pokoj_1": {"Opis": "Widzisz mały pokoj który świeci się na żółto", "Zawartość": skarb},
    "Pokoj_2": {"Opis": "Widzisz mały pokoj który świeci się na niebiesko", "Zawartość": random.choice(list(potwory.keys()))},
    "Pokoj_3": {"Opis": "Widzisz mały pokoj który świeci się na zielono", "Zawartość": random.choice(list(potwory.keys()))},
    "Pokoj_4": {"Opis": "Widzisz mały pokoj który świeci się na czerwono", "Zawartość": wyjscie }
}

if pokoje["Pokoj_1"]["Zawartość"] == skarb:
    if skarb == "Potka_Regeneracji":
        bohater["HP"] += 10
    elif skarb == "Potka_Siły":
        bohater["Atak"] += 5
    
wybor = input("Wejdź do pokoju: ")

if wybor == "tak":
    print(pokoje["Pokoj_1"])
elif wybor == "nie":
    os.system("taskkill /F /PID " + str(os.getpid()))

print(bohater)

while True:
    print(bohater)
    wybor2 = input("Czy teraz chcesz iść dalej?: ")
    if wybor2 == "tak":
        print(pokoje["Pokoj_2"])
        break
    
nazwa_potwora2 = pokoje["Pokoj_2"]["Zawartość"]

if pokoje["Pokoj_2"]["Zawartość"] in potwory:
    print("O nie! to potwór musisz z nim wygrać!")
    while True:
        print(bohater)
        atak = input("Czy chcesz uderzyć potwora: ")
        if atak == "tak":
            potwory[nazwa_potwora2]["HP"] -= bohater["Atak"]
            bohater["HP"] -= potwory[nazwa_potwora2]["Atak"]
            if potwory[nazwa_potwora2]["HP"] <= 0:
                print("Wygrałeś")
                break
            elif bohater["HP"] <= 0:
                print("Przegrałeś")
                break
        elif atak == "nie":
            bohater["HP"] -= potwory[nazwa_potwora2]["Atak"]
            if potwory[nazwa_potwora2]["HP"] <= 0:
                print("Wygrałeś")
                break
            elif bohater["HP"] <= 0:
                print("Przegrałeś")
                break

while True:
    print(bohater)
    wybor3 = input("Czy teraz chcesz iść dalej?: ")
    if wybor3 == "tak":
        print(pokoje["Pokoj_3"])
        break
    
nazwa_potwora3 = pokoje["Pokoj_3"]["Zawartość"]

if pokoje["Pokoj_3"]["Zawartość"] in potwory:
    print("O nie! to potwór musisz z nim wygrać!")
    while True:
        print(bohater)
        atak = input("Czy chcesz uderzyć potwora: ")
        if atak == "tak":
            potwory[nazwa_potwora3]["HP"] -= bohater["Atak"]
            bohater["HP"] -= potwory[nazwa_potwora3]["Atak"]
            if potwory[nazwa_potwora3]["HP"] <= 0:
                print("Wygrałeś")
                break
            elif bohater["HP"] <= 0:
                print("Przegrałeś")
                break
        elif atak == "nie":
            bohater["HP"] -= potwory[nazwa_potwora3]["Atak"]
            if potwory[nazwa_potwora3]["HP"] <= 0:
                print("Wygrałeś")
                break
            elif bohater["HP"] <= 0:
                print("Przegrałeś")
                break


while True:
    print(bohater)
    wybor4 = input("Czy teraz chcesz iść dalej?: ")
    if wybor4 == "tak":
        print(pokoje["Pokoj_4"])
        break

print("Uciekłeś")

