from product import Product
from product_manager import ProductManager

manager = ProductManager()
p1 = Product("Laptop", 1000, 5)
p2 = Product("Miš", 20, 50)

manager.add_product(p1)
manager.add_product(p2)

print("Svi proizvodi:")
manager.display_all_products()
print(f"Ukupna vrednost inventara: {manager.total_inventory_value()}")
