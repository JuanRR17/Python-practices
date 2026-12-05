import sys
import unicodedata

sales = [ #]
  {"id": 1, "product": "Laptop", "client": "Ana García", "date": "2024-01-15", "amount": 1200.50, "quantity": 1},
  {"id": 2, "product": "Ratón", "client": "Carlos López", "date": "2024-01-16", "amount": 25.99, "quantity": 3},
  {"id": 3, "product": "Teclado", "client": "Ana García", "date": "2024-01-17", "amount": 75.00, "quantity": 1},
  {"id": 4, "product": "Monitor", "client": "María Torres", "date": "2024-01-18", "amount": 350.00, "quantity": 1},
  {"id": 5, "product": "Laptop", "client": "Pedro Ruiz", "date": "2024-01-19", "amount": 1200.50, "quantity": 1},
  {"id": 6, "product": "Auriculares", "client": "Laura Díaz", "date": "2024-01-20", "amount": 89.99, "quantity": 3},
  {"id": 7, "product": "Mousepad", "client": "Carlos López", "date": "2024-01-21", "amount": 12.50, "quantity": 5},
  {"id": 8, "product": "Teclado", "client": "María Torres", "date": "2024-01-22", "amount": 75.00, "quantity": 2},
  {"id": 9, "product": "Laptop", "client": "Ana García", "date": "2024-02-01", "amount": 1200.50, "quantity": 1},
  {"id": 10, "product": "Monitor", "client": "Pedro Ruiz", "date": "2024-02-03", "amount": 350.00, "quantity": 2},
  {"id": 11, "product": "Webcam", "client": "Laura Díaz", "date": "2024-02-05", "amount": 65.00, "quantity": 1},
  {"id": 12, "product": "Ratón", "client": "Pedro Ruiz", "date": "2024-02-07", "amount": 25.99, "quantity": 1},
  {"id": 13, "product": "Auriculares", "client": "Ana García", "date": "2024-02-10", "amount": 89.99, "quantity": 2},
  {"id": 14, "product": "Laptop", "client": "María Torres", "date": "2024-02-12", "amount": 1200.50, "quantity": 1},
  {"id": 15, "product": "Mousepad", "client": "Carlos López", "date": "2024-02-14", "amount": 12.50, "quantity": 3},
  {"id": 16, "product": "Teclado", "client": "Laura Díaz", "date": "2024-02-15", "amount": 75.00, "quantity": 1},
  {"id": 17, "product": "Monitor", "client": "Ana García", "date": "2024-02-18", "amount": 350.00, "quantity": 1},
  {"id": 18, "product": "Ratón", "client": "María Torres", "date": "2024-02-20", "amount": 25.99, "quantity": 4},
  {"id": 19, "product": "Webcam", "client": "Pedro Ruiz", "date": "2024-02-22", "amount": 65.00, "quantity": 2},
  {"id": 20, "product": "Laptop", "client": "Carlos López", "date": "2024-02-25", "amount": 1200.50, "quantity": 1}
]

def menu():
    pass
    options = {
        1: "Calculate total sales amount",
        2: "Get sales above a certain amount",
        3: "Find best-selling products",
        4: "Identify unique clients",
        5: "Sort sales by amount",
        6: "Calculate general statistics",
        7: "Calculate statistics by product",
        8: "Calculate statistics by client",
        9: "Exit",
    }
    while True:
        try:
            options_text = "\n".join(f"{key}: {value}" for key, value in options.items())
            choice = int(input(f"Select an option:\n{options_text}\nEnter your choice: "))
            if choice < 1 or choice > len(options):
                print("Invalid option. Please select a valid option.")
            match choice:
                case 1:
                    total = calculate_total_sales()
                    print(f"Total sales amount: ${total:.2f}")
                case 2:
                    get_sales_above_amount()
                case 3:
                    find_best_selling_products()
                case 4:
                    identify_unique_clients()
                case 5:
                    sort_sales_by_amount()
                case 6:
                    calculate_general_statistics()
                case 7:
                    calculate_statistics_by_product()
                case 8:
                    calculate_statistics_by_client()
                case 9:
                    print("Exiting the program.")
                    sys.exit()
        except ValueError:
            print("Please enter a valid number.")
        except (KeyboardInterrupt, EOFError):
            sys.exit("\nExiting the program.")

def main():
    menu()

def show_sale(sale):
    print(
        f"ID: {sale['id']:3} | "
        f"Product: {sale['product']:15} | "
        f"Client: {sale['client']:15} | "
        f"Date: {sale['date']} | "
        f"Amount: ${sale['amount']:9.2f} | "
        f"Quantity: {sale['quantity']}"
        )

def get_sales():
    for sale in sales:
        yield sale

def check_empty_list():
    if not sales:
        print("There are no sales.")
        return False
    else:
        return True

#1
def calculate_total_sales() -> float:
    if not check_empty_list():
        return 0.0
    total_sales: float = 0.0
    for sale in get_sales():
        total_sales += sale["amount"]
    return total_sales


#2
def filter_sales_by_amount(amount):
    for sale in get_sales():
        if sale["amount"] > amount:
            yield sale

def get_sales_above_amount():
    if not check_empty_list():
        return

    while True:
        try:
            amount = float(input("Enter amount to filter: "))

            if amount < 0:
                print("Amount must be positive.")
                continue            
        except ValueError:
            print("Invalid input.")

        except EOFError:
            print("Exiting function.")
            break

        else:
            count = 0

            for sale in filter_sales_by_amount(amount):
                show_sale(sale)
                count += 1

            if count == 0:
                print(f"No sales found above ${amount}")
                continue
            return

#3
def find_best_selling_products():
    if not check_empty_list():
        return

    prod_qty_list = {}
    for sale in get_sales():
        prod_qty_list[sale["product"]] =(
            prod_qty_list.get(sale["product"],0) 
            + sale["quantity"]
            )
    sorted_list = sorted(prod_qty_list.items(), key=lambda par: par[1], reverse=True)

    best = []

    def add_item():
        nonlocal best
        nonlocal sorted_list
        for product in sorted_list:
            if not best:
                yield product
            elif best[0][1] == product[1]:
                yield product

    for product in add_item():
        best.append(product)  

    if not best:
        print("Empty Best-selling products:")
    else:
        print("Best-selling products:")
        for product in best:
            print(f"Product: {product[0]:10} | Quantity: {product[1]}")

#4
def identify_unique_clients():
    if not check_empty_list():
        return

    # set for having unique (not duplicated) clients
    clients = {sale["client"] for sale in get_sales()}
    for client in clients:
        print(f"Client: {client}")

#5
def sort_sales_by_amount():
    if not check_empty_list():
        return
    sorted_list = sorted(sales, key=lambda x: x["amount"], reverse=True)

    for sale in sorted_list:
        show_sale(sale)

#6

def calculate_general_statistics():
    print("=== GENERAL STATISTICS ===")
    if not check_empty_list():
        return
    total = calculate_total_sales()
    average = total / len(sales)
    sorted_list = sorted(sales, key=lambda x: x["amount"])
    min_sale = sorted_list[0]
    max_sale = sorted_list[-1]
    print(f"Total sales amount: ${total:.2f}")
    print(f"Number of sales: {len(sales)}")
    print(f"Average sales amount: ${average:.2f}")
    print(f"Min. sale: ${min_sale}")
    print(f"Max. sale: {max_sale}")
    
#7
"""
Estadísticas por producto 
(cuántas unidades se vendieron, 
cuánto dinero generó cada uno, etc.)
"""
def normalize(text):
    """Elimina acentos y convierte a minúsculas"""
    text = text.lower().strip()
    nfkd_form = unicodedata.normalize('NFKD', text)
    return ''.join([c for c in nfkd_form if not unicodedata.combining(c)])

def find_product(product):
    for sale in sales:
        if normalize(product) == normalize(sale["product"]):
            yield sale

def calculate_statistics_by_product():
    if not check_empty_list():
        return
    while True:
        try:
            product = normalize(input("Enter product: "))

            if product not in (normalize(sale["product"]) for sale in sales):
                raise ValueError

            if not product:
                raise ValueError
            
        except ValueError:
            print("Invalid input.")
            
        except EOFError:
            print("Exiting function.")
            break        
        else:
            sales_by_product = []
            quantity = 0
            amount = 0
            for sale in find_product(product):
                sales_by_product.append(sale)
                quantity += sale["quantity"]
                amount += sale["quantity"] * sale["amount"]

            print(f"=== {product.upper()} STATISTICS ===")
            print(f"Units sold: {quantity}")
            print(f"Total Amount: ${amount:.2f}")
            break
            
#8

def find_client(client):
    for sale in sales:
        if normalize(client) == normalize(sale["client"]):
            yield sale

def calculate_statistics_by_client():
    if not check_empty_list():
        return
    while True:
        try:
            client = normalize(input("Enter client: ").lower())

            if client not in (normalize(sale["client"]) for sale in sales):
                raise ValueError

            if not client:
                raise ValueError
            
        except ValueError:
            print("Invalid input.")
            
        except EOFError:
            print("Exiting function.")
            break        
        else:
            sales_by_client = []
            quantity = 0
            amount = 0
            for sale in find_client(client):
                sales_by_client.append(sale)
                quantity += sale["quantity"]
                amount += sale["quantity"] * sale["amount"]

            print(f"=== {client.upper()} STATISTICS ===")
            print(f"Number of items purchased: {quantity}")
            print(f"Total Amount Spent: ${amount:.2f}")
            break

if __name__ == "__main__":
    main()