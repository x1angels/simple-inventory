
# The class Product has the attributes: name, quantity, price, category,
# the methods total_value, which is used to show the total value of the product items in the inventory
# and show_all_attributes which shows the information of the product
class Product:
    def __init__(self, name, quantity, price, category):
        self.name = name
        self.quantity = quantity
        self.price = price
        self.category = category
        
    def total_value(self):
        return self.price * self.quantity
    def show_all_attributes(self):
        return self.quantity, self.price, self.category

class Inventory:
    def __init__(self):
        # Empty dictionary to store the name and the product, here the key = name_of_the_product and value = product
        self.products = {}
        
    def add_product(self, name, quantity, price, category):
        # This method basically adds products to the inventory
        new_product = Product(name, quantity, price, category)
        self.products[name] = new_product

    def update_product(self, name):
        # This inner loop enters the user in the update product submenu
        while True:
            user_option = input('"n" for name, "q" for quantity, "p" for price or "c" for category. "exit" to cancel: ').lower()
            if user_option == 'exit':
                print('You chose exit.')
                break
            if user_option == 'q':
                while True:
                    user_input = input('Update quantity(positive integer) or exit to cancel: ')
                    if user_input == 'exit':
                        print('You chose exit.')
                        break
                    # This try/except prevents the user from using a string as a quantity
                    try:
                        updated_quantity = float(user_input)
                        if updated_quantity >= 1 and updated_quantity % 1 == 0:
                            updated_quantity = int(updated_quantity)
                            self.products[name].quantity = updated_quantity    # This int() to convert the float in integer
                            break
                        else:
                            print('Must be a positive integer different from zero.')
                    except ValueError:
                        print('Error: Unexpected quantity value.')
            elif user_option == 'p':
                while True:
                    user_input = input('Update price(positive float) or exit to cancel: ')
                    if user_input == 'exit':
                        print('You chose exit.')
                        break
                    # This try/except prevents the user from using a string as a quantity
                    try:
                        updated_price = float(user_input)
                        if updated_price > 0 :
                            self.products[name].price = updated_price    # This int() to convert the float in integer
                            break
                        else:
                            print('Must be a positive float different from zero.')
                    except ValueError:
                        print('Error: Unexpected price value.')
            elif user_option == 'c':
                updated_category = input('Update category: ')
                # Verifies if the updated category is a empty string
                while updated_category.strip() == '':
                    print('Enter a valid category.')
                    updated_category = input('* ')
                self.products[name].category = updated_category

            elif user_option == 'n':
                new_name = input('Update name: ')

                if new_name.strip() == '':
                    print('No empty spaces are allowed.')
                    continue
                # Verifies if the new name of the product is already in the inventory,
                if new_name in self.products:
                    print('Name already in products.')
                # This elif condition is for the case the user enters the same name the product had before, preventing
                # to delete unwittingly the product before updating
                elif new_name == self.products[name].name:
                    print('Name same as before.')
                else:
                    self.products[new_name] = self.products[name]   # Assigns the product value to the new product
                    self.products[new_name].name = new_name         # Assigns the new name to the name attribute of the product
                    del self.products[name]                         # Deletes the product with the 'del' statement
                    name = new_name                                 # Update the name, so it wont operate with the old name if you
                                                                    # use other options
            else:
                print('Exit. ')
                break
              
    def remove_product(self, name):
        del self.products[name] # This just use the del statement to delete the item from the inventory

    def show_inventory_summary(self):
        # Defining the variables to operate
        total_items = len(self.products)
        total_quantity = 0
        total_value = 0
        for key in self.products:
            total_quantity += self.products[key].quantity
            total_value += self.products[key].total_value()         # total_value() is also a Product method used in the 'see' option
        self.show_inventory()
        print('TOTAL ITEMS: {}, TOTAL AMOUNT OF ITEMS: {}, TOTAL VALUE: {}.'.format(total_items, total_quantity, total_value))

    def show_inventory(self):
        max_n = 0
        for n in self.products:
            if len(n) > max_n:
                max_n = len(n)
        print('NAME'.ljust(max_n + 3), 'QUANTITY'.center(14,'_'), 'PRICE'.center(11, '_'), 'CATEGORY'.center(14, '_'))
        for name in self.products:
            product_inf = self.products[name]
            quantity, price, category = product_inf.show_all_attributes()
            print(name.ljust(max_n + 3), str(quantity).rjust(14,'.'), str(price).rjust(11, '.'), category.rjust(14, '.'))
    
shop = Inventory()

def main():
    print('Welcome, user.')
     # This is the base shop inventory
    shop.add_product("apple", 10, 1.0, "food")
    shop.add_product("banana", 3, 1.0, "food")
    shop.add_product("headphones", 3, 20.0, "electronics")
    shop.add_product('smartphone', 2, 200.0, 'technology')

    print('''commands:
    - see: see product
    - add: add product 
    - update: update product
    - remove: remove product
    - showinv: show inventory
    - showsumm: show inventory summary
    - anything else to exit
    ''')

    while True:
        option = input(' - Your option: ').lower()

        if option == 'see':
            name = input('Enter the name of the product: ')
            # Verifies if the product is in the inventory dictionary
            if name not in shop.products:
                print('The product is not in the inventory.')
            else:
                print('Name: {name}, Attributes: {attributes}\nTOTAL VALUE: {total}'.format(name=name, 
                    attributes=shop.products[name].show_all_attributes(), total=shop.products[name].total_value()))

        elif option == 'add':
            out = False     # This is a verifier to effectively exit the 'add' option
            name = input('Enter the name of the product you require to add: ')
            # Names with only empty spaces are not allowed, so this while loop prevents this
            while name.strip() == '':
                print('Enter a valid non empty name or "exit" to exit.')
                name = input('* ')
                if name == 'exit':
                    print('You chose to exit.')
                    out = True
                    break
            if out:
                continue
            if name in shop.products:
                print('The product is already in the inventory.')
            else:
                # try statement to prevent the code breaks when operating quantity if string different from exit
                while True:
                    try:
                        quantity = input('Enter the quantity (positive integer) or "exit" to exit: ')
                        if quantity == 'exit':
                            out = True
                            break
                        quantity = float(quantity)
                        if quantity >= 1 and quantity % 1 == 0:
                            break
                        else:
                            print('Enter a valid quantity. Try again.')
                    except ValueError:
                        print('Error: Unexpected value.')
                if out:
                    continue

                while True:
                    try:
                        price = input('Enter the price (positive float) or "exit" to exit: ')
                        if price == 'exit':
                            out = True
                            break
                        price = float(price)
                        if price > 0:
                            break
                        else:
                            print('Enter a valid price. Try again.')
                    except ValueError:
                        print('Error. Unexpected value.')
                if out:
                    continue
                
                # The while below verifies category is not a empty space
                while True:
                    category = input('Enter the category or "exit" to cancel: ')
                    if category == 'exit':
                        out = True
                        break
                    if category.strip() != '':
                        break
                    else:
                        print('Enter a valid category.')
                if out:
                    continue
                shop.add_product(name, int(quantity), price, category)

        elif option == 'update':
            name = input('Enter the name of the product: ')
            if name not in shop.products:
                print('Product not in inventory.')
            else:
                shop.update_product(name)

        elif option == 'remove':
            name = input('Please, enter the name of the product you want to remove: ')
            # verifies if product name is in inventory
            if name not in shop.products:
                print('Product not in inventory.')
            else:
                print('Are you sure you want to delete this product from inventory? Y: yes')
                remove_verification = input(' - ')
                if remove_verification.lower() == 'y':
                    shop.remove_product(name)
                else:
                    print('It is okay to step back.')
                   
        elif option == 'showinv':
            shop.show_inventory()

        elif option == 'showsumm':
            shop.show_inventory_summary()
        else:
            print('Goodbye user.')
            break
main()

