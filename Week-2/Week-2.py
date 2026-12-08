
def show_menu():
    print("\nWelcome to the Fantasy Item Shop!")
    print("1. Buy Sword - 50 gold")
    print("2. Buy Shield - 40 gold")
    print("3. Buy Potion - 20 gold")
    print("4. Buy Bow - 60 gold")
    print("5. View Inventory")
    print("6. Exit")


def show_inventory(inventory):
    if len(inventory) == 0:
        print("Your inventory is empty!")
    else:
        print("\nYour inventory:")
        for item in inventory:
            print(item)


def can_buy(gold, price):
    return gold >= price


def buy_item(gold, inventory, item_name, price):
    if can_buy(gold, price):
        gold -= price
        inventory.append(item_name)
        print("You bought a", item_name)
        print("You have", gold, "gold left.")
    else:
        print("Not enough gold!")

    return gold


player_name = input("What is your name? ")
player_gold = 100
inventory = []
shop_items = ["Sword", "Shield", "Potion", "Bow"]

while True:
    print("\nHello", player_name)
    print("Your gold:", player_gold)

    show_menu()

    choice = input("Choose an option: ")

    match choice:
        case "1":
            player_gold = buy_item(player_gold, inventory, "Sword", 50)

        case "2":
            player_gold = buy_item(player_gold, inventory, "Shield", 40)

        case "3":
            player_gold = buy_item(player_gold, inventory, "Potion", 20)

        case "4":
            player_gold = buy_item(player_gold, inventory, "Bow", 60)

        case "5":
            show_inventory(inventory)

        case "6":
            print("Thank you for visiting the Fantasy Item Shop!")
            break

        case _:
            print("Invalid option! Please choose 1-6.")
