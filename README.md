# Inventory Management System

## Overview
A beginner-friendly Python project that manages product inventory through a command-line interface. The purpose of this project is to practice Python programming, data validation, file handling, and basic system design by building a functional inventory management system.

## Features
- Add new products to the inventory.
- View all available products.
- Search products by ID or name.
- Update product information.
- Delete products from the inventory.
- Track stock through Stock In and Stock Out operations.
- Alert users when product quantity falls below the reorder level.
- Display inventory summary and total inventory value.
- Validate user inputs to prevent invalid data.
- Prevent duplicate product IDs and names.
- Save and load inventory data using JSON files.

## Technologies
- Python
- JSON
- Python Standard Library

## Requirements
- Python 3.10 or later
- No external libraries required for the core application.

## How to Run
1. Clone this repository:
   git clone https://github.com/Yeewahyayee/Inventory-Management-System.git

2. Navigate to the project directory:
   cd Inventory-Management-System

3. Run the program:
   python main.py

## Data Storage
Product information is stored in a JSON file.
The system loads existing inventory data when the application starts and saves changes to the file, allowing inventory records to persist between sessions.

## Future Improvements
- Add automated testing with pytest.
- Replace JSON storage with SQLite.
- Add a graphical user interface.
- Support product categories and advanced inventory reports.
- Add inventory charts and exportable reports.

## Author
**Paphawarin Pattarapanusak**
Computer Engineering and Digital Technology Student | Year1
GitHub: [Yeewahyayee](https://github.com/Yeewahyayee)