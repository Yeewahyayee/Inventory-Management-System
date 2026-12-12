import math

def normalize_id(product_id):
    """Normalize Product ID before comparison."""
    return product_id.strip().upper()

def normalize_name(name):
    """Normalize product name before comparison."""
    return name.strip().casefold()


def validate_text(value, field_name):
    """Check whether text is valid."""

    if not isinstance(value, str):
        raise ValueError(f"{field_name} must be text.")
    value = value.strip()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    if len(value) > 100:
        raise ValueError(f"{field_name} is too long.")
    return value


def validate_product_id(product_id):
    """Check Product ID format."""
    product_id = validate_text(product_id, "Product ID")

    if len(product_id) > 20:
        raise ValueError("Product ID must not exceed 20 characters.")

    if not all(char.isalnum() or char in "-_" for char in product_id):
        raise ValueError(
            "Product ID may contain only letters, numbers, - and _."
        )
    return normalize_id(product_id)


def validate_price(price):
    """Check price validity."""
    if isinstance(price, bool) or not isinstance(price, (int, float)):
        raise ValueError("Price must be a number.")

    if not math.isfinite(price):
        raise ValueError("Price must be finite.")

    if price < 0:
        raise ValueError("Price cannot be negative.")
    return float(price)


def validate_quantity(quantity, field_name="Quantity"):
    """Check quantity validity."""
    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise ValueError(f"{field_name} must be an integer.")

    if quantity < 0:
        raise ValueError(f"{field_name} cannot be negative.")

    if quantity > 1_000_000:
        raise ValueError(f"{field_name} is too large.")
    
    return quantity


def validate_new_product(product):
    """Validate all fields of a new product."""

    if not isinstance(product, dict):
        raise ValueError("Product must be a dictionary.")

    required_fields = {
        "product_id",
        "name",
        "category",
        "price",
        "quantity",
        "reorder_level"
    }

    if set(product.keys()) != required_fields:
        raise ValueError("Product contains missing or unexpected fields.")

    return {
        "product_id": validate_product_id(product["product_id"]),
        "name": validate_text(product["name"], "Product Name"),
        "category": validate_text(product["category"], "Category"),
        "price": validate_price(product["price"]),
        "quantity": validate_quantity(product["quantity"]),
        "reorder_level": validate_quantity(
            product["reorder_level"],
            "Minimum Stock Level"
        )
    }

def find_product(products, product_id):
    product_id = normalize_id(product_id)
    for product in products:
        if normalize_id(product["product_id"]) == product_id:
            return product

    return None

def add_product(products, new_product):
    try:
        new_product = validate_new_product(new_product)

    except ValueError as error:
        return False, str(error)

    for product in products:
        if normalize_id(product["product_id"]) == new_product["product_id"]:
            return False, "Product ID already exists."

        if normalize_name(product["name"]) == normalize_name(new_product["name"]):
            return False, "Product Name already exists."

    products.append(new_product)
    return True, "Product added successfully."

def search_products(products, keyword):
    keyword = keyword.strip().casefold()
    if not keyword:
        return []
    results = []

    for product in products:
        product_id = product["product_id"].casefold()
        product_name = product["name"].casefold()
        if keyword in product_id or keyword in product_name:
            results.append(product)
    return results

def update_product(products, product_id, updates):
    product = find_product(products, product_id)

    if product is None:
        return False, "Product not found."

    if not isinstance(updates, dict):
        return False, "Updates must be a dictionary."

    allowed_fields = {
        "name",
        "category",
        "price",
        "reorder_level"
    }

    if not updates:
        return False, "No changes provided."

    if not set(updates.keys()).issubset(allowed_fields):
        return False, "Invalid field in update request."

    try:
        new_name = product["name"]
        new_category = product["category"]
        new_price = product["price"]
        new_reorder = product["reorder_level"]
        if "name" in updates:
            new_name = validate_text(
                updates["name"],
                "Product Name"
            )

        if "category" in updates:
            new_category = validate_text(
                updates["category"],
                "Category"
            )

        if "price" in updates:
            new_price = validate_price(updates["price"])

        if "reorder_level" in updates:
            new_reorder = validate_quantity(
                updates["reorder_level"],
                "Minimum Stock Level"
            )

    except ValueError as error:
        return False, str(error)

    for other_product in products:
        if other_product is product:
            continue
        if normalize_name(other_product["name"]) == normalize_name(new_name):
            return False, "Product Name already exists."

    product["name"] = new_name
    product["category"] = new_category
    product["price"] = new_price
    product["reorder_level"] = new_reorder
    return True, "Product updated successfully."


def delete_product(products, product_id):
    product = find_product(products, product_id)
    if product is None:
        return False, "Product not found."

    products.remove(product)
    return True, "Product deleted successfully."

def stock_in(products, product_id, quantity):
    product = find_product(products, product_id)
    if product is None:
        return False, "Product not found."

    try:
        quantity = validate_quantity(quantity, "Stock In Quantity")
        if quantity == 0:
            return False, "Quantity must be greater than zero."

        new_quantity = product["quantity"] + quantity
        validate_quantity(new_quantity, "New Stock Quantity")

    except ValueError as error:
        return False, str(error)

    product["quantity"] = new_quantity
    return True, f"Stock updated. New quantity: {new_quantity}"


def stock_out(products, product_id, quantity):
    product = find_product(products, product_id)
    if product is None:
        return False, "Product not found."

    try:
        quantity = validate_quantity(quantity, "Stock Out Quantity")
        if quantity == 0:
            return False, "Quantity must be greater than zero."

        if quantity > product["quantity"]:
            return False, "Not enough stock."

        new_quantity = product["quantity"] - quantity

    except ValueError as error:
        return False, str(error)
    
    product["quantity"] = new_quantity
    return True, f"Stock updated. New quantity: {new_quantity}"

def get_low_stock(products):
    low_stock_products = []
    for product in products:
        if product["quantity"] <= product["reorder_level"]:
            low_stock_products.append(product)
            
    return low_stock_products


def calculate_inventory_value(products):
    total_value = 0

    for product in products:
        total_value += product["price"] * product["quantity"]

    return total_value
