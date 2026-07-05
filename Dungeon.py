#!/usr/bin/python

import os
import random

imie = input("Wybierz Swoje Imię: ")

bohater = {"Nazwa": imie, "HP": 30, "Atak": 5}

print(bohater)

potwory = {
    "Ogr": {"HP": 15, "Atak": 2.5},
    "Szlam": {"HP": 1, "Atak": 15},
    "Nieumarlak": {"HP": 11, "Atak": 5},
    "Duch": {"HP": 25, "Atak": 4},
    "Duch2": {"HP": 55, "Atak": 40},
}

nagrody = ["Potka_Regeneracji", "Potka_Siły"]

wyjscie = "Wyjscie"

pokoje = {
    "Pokoj_skarb": {
        "Opis": "Widzisz mały pokoj który świeci się na żółto",
        "Zawartość": "skarb",
    },
    "Pokoj_potwor1": {
        "Opis": "Widzisz mały pokoj który świeci się na niebiesko",
        "Zawartość": "potwor",
    },
    "Pokoj_potwor2": {
        "Opis": "Widzisz mały pokoj który świeci się na zielono",
        "Zawartość": "potwor",
    },
    "Pokoj_koniec": {
        "Opis": "Widzisz mały pokoj który świeci się na czerwono",
        "Zawartość": "wyjscie",
    },
}


def potwor_walka(potwor, atrybuty):
    print("O nie! to potwór " + potwor + " musisz z nim wygrać!")
    wynik = None
    while True:
        atak = input("Czy chcesz uderzyć potwora: ")
        if atak == "tak":
            atrybuty["HP"] -= bohater["Atak"]
            bohater["HP"] -= atrybuty["Atak"]
            print(bohater["Nazwa"] + " HP: ", bohater["HP"])
            print(potwor + " HP: ", atrybuty["HP"])
            if atrybuty["HP"] <= 0:
                print("Wygrałeś")
                wynik = "dalej"
                break
            elif bohater["HP"] <= 0:
                print("Przegrałeś")
                wynik = "smierc"
                break
        elif atak == "nie":
            bohater["HP"] -= atrybuty["Atak"]
            if atrybuty["HP"] <= 0:
                print("Wygrałeś")
                wynik = "dalej"
                break
            elif bohater["HP"] <= 0:
                print("Przegrałeś")
                wynik = "smierc"
                break
        else:
            print("Wpisz tak/nie")
    return wynik


def znalazles_skarb(skarb):
    print("Znalazłeś " + skarb)
    if skarb == "Potka_Regeneracji":
        bohater["HP"] += 10
        print("HP + 10")
    elif skarb == "Potka_Siły":
        bohater["Atak"] += 5
        print("Atak + 5")
    return "dalej"

def wejdz_pokoj(pokoj):
    print(pokoj["Opis"])
    if pokoj["Zawartość"] == "skarb":
        skarb = random.choice(nagrody)
        znalazles_skarb(skarb)
        return "dalej"
    elif pokoj["Zawartość"] == "potwor":
        potwor = random.choice(list(potwory.keys()))
        return potwor_walka(potwor, potwory[potwor])
    elif pokoj["Zawartość"] == "wyjscie":
        return "koniec"
    else:
        raise ValueError("nieprawidlowa zawartość: " + pokoj["Zawartość"])

plan_podziemi = [
    "Pokoj_skarb",
    "Pokoj_potwor1",
    "Pokoj_potwor2",
    "Pokoj_skarb",
    "Pokoj_potwor1",
    "Pokoj_koniec",
]

nr_pokoju = 0

while True:
    print(nr_pokoju)

    nastepny_pokoj = plan_podziemi[nr_pokoju]

    wynik = wejdz_pokoj(pokoje[nastepny_pokoj])
    if wynik == "dalej":
        nr_pokoju += 1

    if wynik == "koniec":
        print("Uciekłeś")
        break

    if wynik == "smierc":
        print("Umarłeś")
        break
