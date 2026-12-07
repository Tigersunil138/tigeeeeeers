import csv
import subprocess
import locale
import os

locale.setlocale(locale.LC_ALL, 'sv_SE.UTF-8')


def format_currency(value):
    return locale.currency(value, grouping=True)


def view_garage(cars):
    header = f"{'#':<5} {'MÄRKE':<15} {'MODELL':<20} {'ÅRSMODELL':<12} {'PRIS':<15} {'ANTAL':<10}"
    separator = "-" * 85
    rows = []

    for index, car in enumerate(cars, 1):
        brand = car['brand']
        model = car['model']
        year = car['year']
        price = format_currency(car['price'])
        quantity = car['quantity']

        row = f"{index:<5} {brand:<15} {model:<20} {year:<12} {price:<15} {quantity:<10}"
        rows.append(row)

    inventory_table = "\n".join([header, separator] + rows)
    return inventory_table


def save_cars(cars):
    csv_file_path = "cars.csv"
    # Fixade fältnamnen så de matchar bilarna
    fieldnames = ["id", "brand", "model", "year", "price", "quantity"]

    with open(csv_file_path, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(cars)

    print(f"Data sparades till {csv_file_path}")


def view_car(idx, cars):
    subprocess.run('cls', shell=True)
    # idx börjar på 1 i tabellen, men listan börjar på 0, därav idx - 1
    car = cars[idx - 1]
    
    print("=== DETALJERAD INFO ===")
    print(f"ID:        {car['id']}")
    print(f"Märke:     {car['brand']}")
    print(f"Modell:    {car['model']}")
    print(f"Årsmodell: {car['year']}")
    print(f"Pris:      {format_currency(car['price'])}")
    print(f"Antal:     {car['quantity']} st")
    print("=" * 23)


def add_car(cars):
    subprocess.run('cls', shell=True)
    print("=== LÄGG TILL NY BIL ===")
    
    # Räkna ut nytt unikt ID
    if cars:
        found_max = max(cars, key=lambda item: item['id'])
        new_id = found_max['id'] + 1
    else:
        new_id = 1

    brand = input("Märke: ")
    model = input("Modell: ")
    
    # Felhantering så programmet inte kraschar om man råkar skriva bokstäver
    while True:
        try:
            year = int(input("Årsmodell: "))
            price = float(input("Pris: "))
            quantity = int(input("Antal: "))
            break
        except ValueError:
            print("Ogiltig inmatning! Ange siffror för årsmodell, pris och antal.\n")

    cars.append({
        "id": new_id,
        "brand": brand,
        "model": model,
        "year": year,
        "price": price,
        "quantity": quantity
    })
    print(f"\n{brand} {model} har lagts till i listan!")


def remove_car(cars):
    try:
        idx = int(input("Vilket nummer (#) vill du ta bort? "))
        if 0 < idx <= len(cars):
            removed = cars.pop(idx - 1)
            print(f"Tog bort {removed['brand']} {removed['model']}.")
        else:
            print("Ogiltigt nummer.")
    except ValueError:
        print("Du måste skriva en siffra.")


def edit_car(cars):
    try:
        idx = int(input("Vilket nummer (#) vill du ändra? "))
        if 0 < idx <= len(cars):
            car = cars[idx - 1]
            print(f"\nÄndrar {car['brand']} {car['model']} (lämna tomt för att behålla nuvarande värde):")
            
            brand = input(f"Märke ({car['brand']}): ") or car['brand']
            model = input(f"Modell ({car['model']}): ") or car['model']
            year = input(f"Årsmodell ({car['year']}): ")
            price = input(f"Pris ({car['price']}): ")
            quantity = input(f"Antal ({car['quantity']}): ")

            car['brand'] = brand
            car['model'] = model
            if year: car['year'] = int(year)
            if price: car['price'] = float(price)
            if quantity: car['quantity'] = int(quantity)
            
            print("Bilen har uppdaterats!")
        else:
            print("Ogiltigt nummer.")
    except ValueError:
        print("Felaktig inmatning vid ändring av siffror.")


def load_data(filename):
    cars = []
    # Skapa en tom fil om den inte finns än så programmet inte kraschar
    if not os.path.exists(filename):
        return cars

    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            cars.append({
                "id": int(row['id']),
                "brand": row['brand'],
                "model": row['model'],
                "year": int(row['year']), # Ändrade till int så det inte blir .0
                "price": float(row['price']),
                "quantity": int(row['quantity'])
            })
    return cars


# --- HUVUDPROGRAM ---
cars = load_data('cars.csv')

while True:
    subprocess.run('cls', shell=True)
    print(view_garage(cars))
    print("-" * 85)
    
    option = input("Vad vill du göra? [# = visa | L = lägg till | T = ta bort | E = ändra | Q = spara & avsluta]: ").strip().upper()

    if option.isdigit():
        idx = int(option)
        if 0 < idx <= len(cars):
            view_car(idx, cars)
            input("\nTryck Enter för att gå tillbaka...")
        else:
            input("Numret finns inte i listan. Tryck Enter...")

    elif option == "L":
        add_car(cars)
        input("\nTryck Enter för att fortsätta...")

    elif option == "T":
        remove_car(cars)
        input("\nTryck Enter för att fortsätta...")

    elif option == "E":
        edit_car(cars)
        input("\nTryck Enter för att fortsätta...")

    elif option == "Q":
        save_cars(cars)
        print("Avslutar programmet...")
        break