class Product:
    pass


p1 = Product()
p2 = Product()

p1.name = "Notebook"
p1.price = 70

p2.name = "USB Drive"
p2.price = 250

print(p1.name, p1.price)
print(p2.name, p2.price)

p1.price = 80
print(p1.name, p1.price)
