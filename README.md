# Simple Inventory Manager

This console program helps manage an inventory and its products. It allows you to search for products, add products,
update products, remove products, see the inventory and its summary. This is a short project to put into practice the Class and Object concepts.

## Features

- Add new products
- Remove existing products
- View detailed information of a specific product
- Update existing products
- Show full inventory
- Show inventory summary (The full inventory, total of different items, total amount of items, total value of the inventory)
- Exit the program

## How to run

> python simple_inventory.py

## How it works

This program consists of two classes: Product and Inventory.

### Product class

- Attributes
    - name (string)
    - quantity (integer)
    - price (float)
    - category (string)
- Methods
    - total_value() -> returns the total value of the product (quantity*price). Used in the inventory summary and when viewing a specific product
    - show_all_attributes() -> returns the quantity, price and category attributes of a product

### Inventory class

- Attributes
    - products -> the dictionary where the products are stored, {key = product name: value = Product object}
- Methods
    - add_product()
    - update_product()
    - remove_product()
    - show_inventory_summary()
    - show_inventory()

## How It Works

### Add Product

Adds a new product to the inventory. Validations include:
- Name cannot exist already in the inventory
- Name cannot be an empty space
- Quantity must be positive integer (q>=1)
- Price must be a positive number (p>0)
- Category cannot be an empty space
This program includes input validations to prevent crashes from invalid data.

### Remove Product

Deletes the product from the inventory using a del statement. 
If the product does not exists, a message is displayed. If it does, then the program asks for deleting confirmation where 'y' is for confirmation and anything else to cancel the operation.

### See Product

Shows all information related to an existing product and calculates its total value using the total_value() method of the Product class. It also shows the total value on the screen

### Update Product

Updates an existing product information. Validations are similar to add product
Inside the submenu you can choose:
- 'n' for updating the name
- 'q' for updating the quantity
- 'p' for updating the price
- 'c' for updating the category
- 'exit' to cancel
You can update one or more attributes as needed.

### Show Inventory and Summary

- showinv -> displays the actual inventory
- showsumm -> displays the inventory and its summary, which includes:
    - the total different items
    - total amount of items
    - total value

## Technologies / Concepts Practiced

- Python 3
- Object-Oriented Programming (OOP)
- Dictionaries
- Input validation
- Interactive console menu

## Planned Improvements

- Modify the program so it can work with a predefined inventory in a csv format
- Save the inventory in a csv file so data persists after closing the program
- Extract repeated validations into reusable functions (especially between add and update)
