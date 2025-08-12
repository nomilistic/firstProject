import json

with open("products.json", "r") as file:
    products = json.load(file)

print("All products:")

# List all products
for p in products:
    print(f"{p['name']}")

# company is apple
print("All products from apple:")
for p in products:
    if p['company'] == "Apple":
        print(p['name'])

print("all black colored products:")
for p in products:
    if p['color'] == "black":
        print(p['name'])

print("all products from 400 to 1200:")
for p in products:
    if p['price'] >= 400 and p['price']<=1200:
        print(p['name'])



