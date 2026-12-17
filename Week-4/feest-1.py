aanmeldingen = set()
playlist = []
status = {}


def menu():
    print("\n========== SCHOOLFEEST ==========")
    print("1. Registreer aanmeldingen")
    print("2. Bekijk aanmeldingen")
    print("3. Voeg nummer toe aan playlist")
    print("4. Bekijk playlist")
    print("5. Verwerk betaling")
    print("6. Verwerk aanwezigheid")
    print("7. Bekijk status")
    print("8. Einde programma")
    print("================================")


def registreer_aanmeldingen():
    namen = input("Geef namen op (gescheiden door komma's): ")
    nieuwe_namen = namen.split(",")

    for naam in nieuwe_namen:
        naam = naam.strip()

        if naam:
            if naam not in aanmeldingen:
                aanmeldingen.add(naam)
                status[naam] = (False, False)
                print(naam, "is aangemeld.")
            else:
                print(naam, "is al aangemeld.")


def bekijk_aanmeldingen():
    if not aanmeldingen:
        print("Er zijn nog geen aanmeldingen.")
    else:
        print("\nAangemelde personen:")
        for naam in sorted(aanmeldingen):
            print(naam)


def voeg_nummer_toe():
    titel = input("Geef de titel van het nummer: ")
    artiest = input("Geef de naam van de artiest: ")

    playlist.append((artiest, titel))
    print("Nummer toegevoegd aan de playlist.")


def bekijk_playlist():
    if not playlist:
        print("De playlist is nog leeg.")
    else:
        print("\nPlaylist:")
        for artiest, titel in playlist:
            print(titel, "-", artiest)


def verwerk_betaling():
    naam = input("Voor wie is er betaald? ")

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (True, aanwezig)
        print("Betaling voor", naam, "is verwerkt.")
    else:
        print(naam, "is niet aangemeld.")


def verwerk_aanwezigheid():
    naam = input("Welke persoon is aangekomen op het feest? ")

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (betaald, True)
        print(naam, "is aanwezig.")
    else:
        print(naam, "is niet aangemeld.")


def bekijk_status():
    naam = input("Van welke persoon wil je de status zien? ")

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]

        print("\nStatus van", naam)
        print("Aangemeld: Ja")
        print("Betaald:", "Ja" if betaald else "Nee")
        print("Aanwezig:", "Ja" if aanwezig else "Nee")
    else:
        print(naam, "is niet aangemeld.")


while True:
    menu()
    keuze = input("Kies een optie: ")

    match keuze:
        case "1":
            registreer_aanmeldingen()
        case "2":
            bekijk_aanmeldingen()
        case "3":
            voeg_nummer_toe()
        case "4":
            bekijk_playlist()
        case "5":
            verwerk_betaling()
        case "6":
            verwerk_aanwezigheid()
        case "7":
            bekijk_status()
        case "8":
            print("Het programma wordt afgesloten. Tot ziens!")
            break
        case _:
            print("Ongeldige keuze. Probeer opnieuw.")
