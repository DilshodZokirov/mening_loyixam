"""Oddiy restoran menyusi va buyurtma terminal dasturi."""

MENU = [
    {"id": 1, "name": "Osh", "price": 28000, "category": "Milliy taomlar"},
    {"id": 2, "name": "Lag'mon", "price": 25000, "category": "Milliy taomlar"},
    {"id": 3, "name": "Manti (5 dona)", "price": 22000, "category": "Milliy taomlar"},
    {"id": 4, "name": "Burger", "price": 32000, "category": "Fast food"},
    {"id": 5, "name": "Lavash", "price": 30000, "category": "Fast food"},
    {"id": 6, "name": "Choy", "price": 5000, "category": "Ichimliklar"},
    {"id": 7, "name": "Cola", "price": 10000, "category": "Ichimliklar"},
]


def show_menu():
    print("\n=== RESTORAN MENYUSI ===")
    current_category = None
    for item in MENU:
        if item["category"] != current_category:
            current_category = item["category"]
            print(f"\n{current_category}:")
        print(f'{item["id"]}. {item["name"]} — {item["price"]:,} soʻm')


def take_order():
    cart = {}
    while True:
        show_menu()
        choice = input("\nTaom raqamini kiriting (yakunlash uchun 0): ").strip()
        if choice == "0":
            break
        if not choice.isdigit():
            print("Iltimos, taom raqamini kiriting.")
            continue

        item = next((food for food in MENU if food["id"] == int(choice)), None)
        if item is None:
            print("Bunday raqamdagi taom topilmadi.")
            continue

        quantity_text = input("Nechta buyurtma qilasiz? ").strip()
        if not quantity_text.isdigit() or int(quantity_text) < 1:
            print("Miqdor kamida 1 bo'lishi kerak.")
            continue

        quantity = int(quantity_text)
        cart[item["id"]] = cart.get(item["id"], 0) + quantity
        print(f'{item["name"]} savatga qoʻshildi.')

    if not cart:
        print("\nBuyurtma berilmadi.")
        return

    print("\n=== BUYURTMA CHEKI ===")
    total = 0
    for item in MENU:
        quantity = cart.get(item["id"], 0)
        if quantity:
            subtotal = item["price"] * quantity
            total += subtotal
            print(f'{item["name"]} x {quantity} = {subtotal:,} soʻm')
    print("-" * 28)
    print(f"JAMI: {total:,} soʻm")
    print("Buyurtmangiz uchun rahmat!")


def main():
    print("Restoran buyurtma tizimiga xush kelibsiz!")
    while True:
        print("\n1. Menyuni ko'rish")
        print("2. Buyurtma berish")
        print("0. Chiqish")
        choice = input("Tanlang: ").strip()
        if choice == "1":
            show_menu()
        elif choice == "2":
            take_order()
        elif choice == "0":
            print("Xayr, yana kutib qolamiz!")
            break
        else:
            print("Noto'g'ri tanlov. Qayta urinib ko'ring.")


if __name__ == "__main__":
    main()
