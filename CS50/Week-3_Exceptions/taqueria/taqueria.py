entrees ={
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}
total = 0
order = []
while True:
    try:
        user_input = input("Item: ").lower().strip()
        for key, value in entrees.items():
            if key.lower() == user_input:
                order.append({key, value})
                total += value
    except KeyError:
        pass
    except EOFError:
        print("\n")
        break
    else:
        print(f"Total: ${total:.2f}")
