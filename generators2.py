def product_generator():
    products = ["Laptop", "ipad"]

    for product in products:
        yield product


products = product_generator()

for item in products:
    print("Product:", item)