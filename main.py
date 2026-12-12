#USER INTERACTION
import math
from storage import load_inventory, save_inventory
from inventory import (
    find_product,
    add_product,
    search_products,
    update_product,
    delete_product,
    stock_in,
    stock_out,
    get_low_stock,
    calculate_inventory_value
)

#INPUT VALIDATION

def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter a number greater than zero.")

        except ValueError:
            print("Invalid input. Please enter an integer.")

def get_non_negative_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >= 0:
                return value

            print("Please enter a non-negative number.")

        except ValueError:
            print("Invalid input. Please enter an integer.")

def get_non_negative_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Value cannot be negative.")

        except ValueError:
            print("Invalid input. Please enter a valid price.")


def get_optional_non_negative_float(prompt):
    while True:
        value = input(prompt).strip()
        if value == "":
            return None
        try:
            number = float(value)
            if number >= 0:
                return number
            print("Value cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_optional_non_negative_int(prompt):
    while True:
        value = input(prompt).strip()
        if value == "":
            return None
        try:
            number = int(value)
            if number >= 0:
                return number
            print("Value cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter an integer.")

#DISPLAY FUNC

def display_products(products):
    if not products:
        print("No products found.")
        return
    print("-" * 90)
    print(
        f"{'ID':<10}"
        f"{'Name':<22}"
        f"{'Category':<18}"
        f"{'Price':>12}"
        f"{'Quantity':>10}"
        f"{'Minimum':>10}"
    )
    print("-" * 90)

    for product in products:
        print(
            f"{product['product_id']:<10}"
            f"{product['name']:<22}"
            f"{product['category']:<18}"
            f"{product['price']:>12,.2f}"
            f"{product['quantity']:>10}"
            f"{product['reorder_level']:>10}"
        )
    print("-" * 90)

def save_changes(products):
    try:
        save_inventory(products)
        print("Data saved successfully.")
    except OSError as error:
        print(f"Could not save data: {error}")

#PRODUCT MENU FUNC

def add_product_menu(products):
    print("\n--- Add Product ---")

    product = {
        "product_id": get_non_empty_input("Product ID: ").upper(),
        "name": get_non_empty_input("Product Name: "),
        "category": get_non_empty_input("Category: "),
        "price": get_non_negative_float("Price: "),
        "quantity": get_non_negative_int("Quantity: "),
        "reorder_level": get_non_negative_int("Minimum Stock Level: ")
    }

    if add_product(products, product):
        print("Product added successfully.")
        save_changes(products)
    else:
        print("This Product ID already exists.")

def view_inventory_menu(products):
    print("\n--- Inventory List ---")
    display_products(products)

def search_product_menu(products):
    print("\n--- Search Product ---")
    keyword = get_non_empty_input("Enter Product ID or Name: ")
    results = search_products(products, keyword)

    if results:
        display_products(results)
    else:
        print("No matching products found.")


def update_product_menu(products):
    print("\n--- Update Product ---")
    product_id = get_non_empty_input("Enter Product ID: ").upper()
    product = find_product(products, product_id)

    if product is None:
        print("Product not found.")
        return
    print("\nCurrent Product Information:")
    display_products([product])
    print("\nPress Enter to keep the current value.")
    updates = {}

    new_name = input("New Name: ").strip()
    if new_name:
        updates["name"] = new_name

    new_category = input("New Category: ").strip()
    if new_category:
        updates["category"] = new_category

    new_price = get_optional_non_negative_float("New Price: ")
    if new_price is not None:
        updates["price"] = new_price

    new_reorder = get_optional_non_negative_int("New Minimum Stock: ")
    if new_reorder is not None:
        updates["reorder_level"] = new_reorder

    if not updates:
        print("No changes were made.")
        return

    if update_product(products, product_id, updates):
        print("Product updated successfully.")
        save_changes(products)


def delete_product_menu(products):
    print("\n--- Delete Product ---")
    product_id = get_non_empty_input("Enter Product ID: ").upper()
    product = find_product(products, product_id)

    if product is None:
        print("Product not found.")
        return

    print(f"Product: {product['name']}")

    confirmation = input(
        "Are you sure you want to delete this product? (y/n): "
    )

    if confirmation.strip().lower() == "y":
        if delete_product(products, product_id):
            print("Product deleted successfully.")
            save_changes(products)
    else:
        print("Delete operation cancelled.")


# STOCK MANAGEMENT

def stock_in_menu(products):
    print("\n--- Stock In ---")
    product_id = get_non_empty_input("Enter Product ID: ").upper()
    quantity = get_positive_int("Quantity received: ")
    success, message = stock_in(products, product_id, quantity)
    print(message)

    if success:
        save_changes(products)


def stock_out_menu(products):
    print("\n--- Stock Out ---")
    product_id = get_non_empty_input("Enter Product ID: ").upper()
    quantity = get_positive_int("Quantity to remove: ")
    success, message = stock_out(products, product_id, quantity)
    print(message)

    if success:
        save_changes(products)

def low_stock_menu(products):
    print("\n--- Low Stock Alert ---")
    low_stock_products = get_low_stock(products)

    if low_stock_products:
        print("The following products need restocking:")
        display_products(low_stock_products)
    else:
        print("All products have sufficient stock.")


# INVENTORY SUMMARY

def inventory_summary_menu(products):
    print("\n--- Inventory Summary ---")
    total_product_types = len(products)

    total_units = sum(
        product["quantity"] for product in products
    )

    total_value = calculate_inventory_value(products)
    print(f"Product Types: {total_product_types}")
    print(f"Total Units in Stock: {total_units}")
    print(f"Total Inventory Value: {total_value:,.2f} THB")


# MAIN MENU

def show_menu():
    print("\n" + "=" * 45)
    print("       INVENTORY MANAGEMENT SYSTEM")
    print("=" * 45)
    print("1. Add Product")
    print("2. View Inventory")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Stock In")
    print("7. Stock Out")
    print("8. Low Stock Alert")
    print("9. Inventory Summary")
    print("0. Exit")
    print("=" * 45)


def main():
    try:
        products = load_inventory()

    except (OSError, ValueError) as error:
        print(f"Could not load inventory: {error}")
        return

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_product_menu(products)

        elif choice == "2":
            view_inventory_menu(products)

        elif choice == "3":
            search_product_menu(products)

        elif choice == "4":
            update_product_menu(products)

        elif choice == "5":
            delete_product_menu(products)

        elif choice == "6":
            stock_in_menu(products)

        elif choice == "7":
            stock_out_menu(products)

        elif choice == "8":
            low_stock_menu(products)

        elif choice == "9":
            inventory_summary_menu(products)

        elif choice == "0":
            print("Thank you for using Inventory Management System.")
            break

        else:
            print("Invalid choice. Please select 0-9.")

if __name__ == "__main__":
    main()

def get_non_negative_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if not math.isfinite(value):
                print("Please enter a finite number.")
                continue

            if value >= 0:
                return value

            print("Value cannot be negative.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")
