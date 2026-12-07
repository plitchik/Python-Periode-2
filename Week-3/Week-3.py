menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}

def toon_menu():
    print("--- MENU ---")
    for gerecht,prijs in menu.items():
        print(f"{gerecht:<10} €{prijs}")


def do_order():
    order=input("Wat will je bestellen?").lower()
    if order in menu:
        print(f"U heeft {order} besteld.")
    else:
        print("Dit gerecht staat niet op het menu.")


while True:
    print("--- HOOFDMENU ---")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - rond de bestelling af")

    option=input("Select option: ")

    match option:
        case "1":
            toon_menu()
        case "2":
            do_order()
        case "3":
            print("Bedankt voor uw bezoek!")
            break
        case _:
            print("Ongeldige invoer. Probeer opnieuw.")

            
            