def fun():
    product = {
        "Pen": 10,
        "Book": 5,
        "Pencil": 20,
        "eraser":0
    }

    print("Available Product:", product)

    name = input("Enter product name: ").title()
    qty = int(input("Enter quantity: "))

    if name in product:
        if product[name] >= qty and qty > 0:
            product[name] -= qty
            print("Purchase successful.")
            print("Remaining qty:", product[name])
        else:
            print("Qty not available.")
    else:
        print("Product not found.")

    print(f"\nUpdated inventory: {product}")

    print("\nOut of stock products:")

    for name, quantity in product.items():
        if quantity == 0:
            print(name)


fun()