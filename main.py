products = {
    "Lucky Me Pancit Canton": 15.00,
    "Coca-Cola": 20.00,
    "Piattos": 18.00
}

print("===== TindaKo Inventory =====\n")

for number, (product, price) in enumerate(products.items(), start=1):
    print(f"{number}. {product} - ₱{price:.2f}")