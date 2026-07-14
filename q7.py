import json

products = [
    {"name": "Laptop", "price": 50000, "category": "Electronics", "quantity": 3},
    {"name": "Mouse", "price": 700, "category": "Electronics", "quantity": 10},
    {"name": "Keyboard", "price": 1200, "category": "Electronics", "quantity": 5},
    {"name": "Chair", "price": 2500, "category": "Furniture", "quantity": 2},
    {"name": "Table", "price": 4500, "category": "Furniture", "quantity": 0},
    {"name": "Bottle", "price": 300, "category": "Kitchen", "quantity": 15}
]


def low_stock(products, threshold):
    for product in products:
        if product["quantity"] < threshold:
            yield product


def expensive_items(products, min_price):
    for product in products:
        if product["price"] > min_price:
            yield product


print("Low Stock Products")
p = list(low_stock(products,5))
print(p,"\n")

print("Expensive Products")
q = list(expensive_items(products,1000))
print(q,"\n")


category = input("Enter category: \n")

upper_names = []
for product in products:
    if product["category"] == category:
        upper_names.append(product["name"].upper())

print("Uppercase Names:", upper_names,"\n")
products = list(map(lambda product: {**product,"price": product["price"] * 1.10},products
    )
)
print("After 10% Price Increase")
for p in products:
    print(p)

in_stock = list(
    filter(lambda product: product["quantity"] > 0,products))

print("In Stock Products")
for p in in_stock:
    print(p)

with open("inventory.json", "w") as file:
    json.dump(products, file)


with open("inventory.json", "r") as file:
    data = file.read()

print("\nInventory File Contents")
print(data)

print("Total Characters:", len(data))