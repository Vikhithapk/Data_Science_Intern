import csv
import os
from datetime import datetime

FILE_NAME = 'inventory.csv'

class InventoryManager:
    def __init__(self):
        self.products = []
        self.load_inventory()
    
    def load_inventory(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME, 'r') as f:
                    reader = csv.DictReader(f)
                    self.products = list(reader)
                print(f"✓ Loaded {len(self.products)} products\n")
            except Exception as e:
                print(f"✗ Error loading: {e}\n")
    
    def save_inventory(self):
        if self.products:
            with open(FILE_NAME, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['Product_ID', 'Name', 'Price', 'Quantity'])
                writer.writeheader()
                writer.writerows(self.products)
            print("✓ Inventory saved\n")
    
    def add_product(self):
        print("\n--- Add Product ---")
        product_id = input("Product ID: ").strip()
        
        if any(p['Product_ID'] == product_id for p in self.products):
            print("✗ Product ID already exists!\n")
            return
        
        name = input("Product Name: ").strip()
        
        try:
            price = float(input("Price ($): "))
            quantity = int(input("Quantity: "))
            
            if price < 0 or quantity < 0:
                print("✗ Price and Quantity must be non-negative!\n")
                return
            
            new_product = {
                'Product_ID': product_id,
                'Name': name,
                'Price': price,
                'Quantity': quantity
            }
            self.products.append(new_product)
            self.save_inventory()
            print(f"✓ Product '{name}' added successfully!\n")
        except ValueError:
            print("✗ Invalid input! Price and Quantity must be numbers\n")
    
    def remove_product(self):
        print("\n--- Remove Product ---")
        if not self.products:
            print("✗ No products to remove\n")
            return
        
        product_id = input("Product ID to remove: ").strip()
        
        original_count = len(self.products)
        self.products = [p for p in self.products if p['Product_ID'] != product_id]
        
        if len(self.products) < original_count:
            self.save_inventory()
            print("✓ Product removed successfully!\n")
        else:
            print("✗ Product not found!\n")
    
    def search_product(self):
        print("\n--- Search Product ---")
        query = input("Enter Product ID or Name: ").strip().lower()
        
        results = [p for p in self.products 
                   if query in p['Product_ID'].lower() or query in p['Name'].lower()]
        
        if results:
            print(f"\n✓ Found {len(results)} product(s):\n")
            self.display_products(results)
        else:
            print("✗ No products found\n")
    
    def update_stock(self):
        print("\n--- Update Stock ---")
        if not self.products:
            print("✗ No products available\n")
            return
        
        product_id = input("Product ID: ").strip()
        
        product = next((p for p in self.products if p['Product_ID'] == product_id), None)
        
        if not product:
            print("✗ Product not found!\n")
            return
        
        try:
            new_qty = int(input(f"New Quantity (Current: {product['Quantity']}): "))
            
            if new_qty < 0:
                print("✗ Quantity must be non-negative!\n")
                return
            
            old_qty = product['Quantity']
            product['Quantity'] = str(new_qty)
            self.save_inventory()
            print(f"✓ Stock updated for '{product['Name']}': {old_qty} → {new_qty}\n")
        except ValueError:
            print("✗ Quantity must be a number\n")
    
    def view_inventory(self):
        print("\n--- View Inventory ---")
        if not self.products:
            print("✗ Inventory is empty\n")
            return
        
        self.display_products(self.products)
    
    def display_products(self, products=None):
        if products is None:
            products = self.products
        
        print(f"{'='*90}")
        print(f"{'ID':<12} {'Name':<20} {'Price':<15} {'Quantity':<12} {'Total Value':<15}")
        print(f"{'-'*90}")
        
        for p in products:
            try:
                price = float(p['Price'])
                qty = int(p['Quantity'])
                total = price * qty
                print(f"{p['Product_ID']:<12} {p['Name']:<20} ${price:<14.2f} {qty:<12} ${total:<14.2f}")
            except (ValueError, KeyError):
                pass
        
        print(f"{'='*90}\n")
    
    def total_inventory_value(self):
        print("\n--- Total Inventory Value ---")
        if not self.products:
            print("✗ Inventory is empty\n")
            return
        
        total = 0
        for p in self.products:
            try:
                price = float(p['Price'])
                qty = int(p['Quantity'])
                total += price * qty
            except (ValueError, KeyError):
                pass
        
        print(f"✓ Total Inventory Value: ${total:.2f}\n")
    
    def inventory_summary(self):
        print("\n--- Inventory Summary ---")
        if not self.products:
            print("✗ Inventory is empty\n")
            return
        
        total_products = len(self.products)
        total_units = sum(int(p['Quantity']) for p in self.products if p['Quantity'].isdigit())
        total_value = sum(float(p['Price']) * int(p['Quantity']) 
                         for p in self.products 
                         if p['Price'] and p['Quantity'].isdigit())
        
        print(f"Total Products: {total_products}")
        print(f"Total Units in Stock: {total_units}")
        print(f"Total Inventory Value: ${total_value:.2f}\n")

def display_menu():
    print("\n" + "="*60)
    print("INVENTORY MANAGEMENT SYSTEM".center(60))
    print("="*60)
    print("1. Add Product")
    print("2. Remove Product")
    print("3. Search Product")
    print("4. Update Stock")
    print("5. View Inventory")
    print("6. Total Inventory Value")
    print("7. Inventory Summary")
    print("8. Exit")
    print("="*60)

def main():
    manager = InventoryManager()
    
    while True:
        display_menu()
        choice = input("Select an option (1-8): ").strip()
        
        if choice == '1':
            manager.add_product()
        elif choice == '2':
            manager.remove_product()
        elif choice == '3':
            manager.search_product()
        elif choice == '4':
            manager.update_stock()
        elif choice == '5':
            manager.view_inventory()
        elif choice == '6':
            manager.total_inventory_value()
        elif choice == '7':
            manager.inventory_summary()
        elif choice == '8':
            print("\n✓ Exiting... Inventory saved!")
            break
        else:
            print("✗ Invalid option! Please select 1-8.\n")
        
        input("Press Enter to continue...")

if __name__ == "__main__":
    main()