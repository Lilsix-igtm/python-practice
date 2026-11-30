from product import Product
import json
from datetime import datetime
class Store:
    def __init__(self):
        self.shop = []
        self.sales = []
        self.load_products()
        self.load_sales()



    def add_product(self):
        name = input('Enter product name')

        while True:
            price = input('Enter product price')
            try:
                price = float(price)
                if price > 0:
                    break
                else:
                    print('Invalid!!!')
            except ValueError:
                print('Invalid, must be a number E.G (10.3, 39.4)')
                

        while True:
            quantity = input('Enter product quantity')
            try:
                quantity = int(quantity)
                if quantity >= 0:
                    break
                else:
                    print('Invalid!!!')
            except ValueError:
                print('Must be a number!!!')
                
            
        category = input('Enter product category')

        while True:
            product_id = input('Enter product id')
            id_exists = False

            for items in self.shop:     
                if product_id == items.product_id:
                    id_exists = True
                    break

            if id_exists:
                print('Product Id is already existing!!!')
            else:
                break
        
        product1 = Product(name, price, quantity, category, product_id)
        self.shop.append(product1)
        self.save_products()

    def view_product(self):
        if len(self.shop) == 0:
            print('No products available')
        else:
            for i in self.shop:
                print(f'Available: {i.name} - {i.price} - {i.category} - {i.quantity} - {i.product_id}')

    def search_product(self):
        pro_id = input('Search using product id:')
        for s in self.shop:
            if s.product_id == pro_id:
                print(f'Hey {s.name}- {s.price} - {s.category} - {s.quantity} - {s.product_id}')
                break
        else:
            print('Not available')

    def edit_product(self):
        pro_id = input('Search using product id:')
        for u in self.shop:
            if u.product_id == pro_id:
                print(f'Hey {u.name} - {u.price} - {u.category} - {u.quantity} - {u.product_id}')
                new_name = input(f'Edit {pro_id} name:')
                if new_name != '':
                    u.name = new_name
                    
                while True:
                    new_price = input(f'Edit {pro_id} price:')
                    if new_price != '':
                        try:
                            price = float(new_price)
                            if price > 0:
                                u.price = price
                                break
                            else:
                                print('Must be greater than Zero!')
                        except ValueError:
                            print('invalid price! please enter a number E.G (10.0, 25.3).')
                    else:
                        break

                while True:
                    new_quantity = input(f'Edit {pro_id} quantity:')
                    if new_quantity != '':
                        try:
                            quantity = int(new_quantity)
                            if quantity >= 0:
                                u.quantity = quantity
                                break
                            else:
                                print('Mistake in input!')
                        except ValueError:
                            print('Invalid Quantity pls enter a number E.G (10, 25)')
                    else:
                        break

    
                new_category = input(f'Edit {pro_id} category:')
                if new_category != '':
                    u.category = new_category
                    
                while True:
                    new_id = input(f'Edit {pro_id}:')
                    if new_id != '':
                        id_exists = False
                
                        for d in self.shop:
                            if d is not u and d.product_id == new_id:
                                id_exists = True
                                break
                        

                        if id_exists:
                            print('product ID already exists!!!')
                        else:
                            u.product_id = new_id
                            break
                    else:
                        break
                print('product updated successfully!')
                break    

        else:
            print('Does no exist!')
        self.save_products()

    def remove_product(self):
        print(self.shop)
        pro_id = input('Input product ID you would like to delete:')
        for item in self.shop:
            print(item)
            
            if item.product_id == pro_id:
                self.shop.remove(item)
                print('Succesfully deleted')
                break
        else:
            print('Cant be found')
        self.save_products()


    def restock(self):
        product_ids = input('Enter product IDs you want to restock: ')
        product_ids = product_ids.split(',')

        found_products = []
    
        # Search for all the entered product IDs
        for pro_id in product_ids:
            pro_id = pro_id.strip()

            for item in self.shop:
                if item.product_id == pro_id:
                    found_products.append(item)
                    break

    
        if found_products:
            print('Products found:')

            for item in found_products:
                print(f'{item.name} | ID: {item.product_id} | Current stock: {item.quantity}')

            # Restock each product individually
            for item in found_products:
                print(f'\nRestocking {item.name}')

                while True:
                    new_stock = input('Enter additional quantity: ')

                    try:
                        new_stock = int(new_stock)

                        if new_stock > 0:
                            break
                        else:
                            print('Quantity must be greater than zero!')

                    except ValueError:
                        print('Please enter a valid whole number!')

                # Add the new stock to existing stock
                item.quantity += new_stock

                print(f'Updated stock for {item.name}: {item.quantity}')

        else:
            print('No matching products found.')
        self.save_products()


    def sell_product(self):
        print(f'{self.shop} \nWhat would you like to pruchase Enter ID below')
        pro_id = input('Enter your preferred ID (e.g. P001, p002):')
        pro_ids = [p.strip() for p in pro_id.split(',') if p.strip() != '']

        sold = []
        missing = []

        for p_id in pro_ids:
            found = None
            for item in self.shop:
                if item.product_id == p_id:
                    found = item
                    break


            if found:
                sold.append(found)
            else:
                missing.append(p_id)

        if missing:
            print(f"These IDs not found: {', '.join(missing)}")

        if not sold:
            print('No valid products to sell.')
            return
        else:
            print('\nValid products:')
            for p in sold:
                print(f'{p.name} Available:{p.quantity}')

        while True:
            qty = input(f'Enter quantites for the {len(sold)} valid products valid products(e.g. 2, 5)')
            if qty == '':
                print('cancelled')
                return

            try:
                quantities = [int(q.strip()) for q in qty.split(',') if q.strip() != '']
                if any(q <= 0 for q in quantities):
                    print('Must be greater than zero')
                    continue
            except ValueError:
                print('Use figures only')
                continue
                

            if len(quantities) != len(sold):
                print(f'You have {len(sold)} valid products but you entered {len(quantities)} quantity')
                print(f"Example for {len(sold)} products: {','.join(['1']* len(sold))}")
                continue
            break

        grand_total = 0
        for item, qty in zip(sold, quantities):
            if item.quantity < qty:
                print(f'{item.name} - only {item.quantity} left, you asked {qty} - Skipped')
                continue
            else:
                total = qty * item.price
                item.quantity -= qty
                grand_total += total
                sale_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                sale = {
                    'product_id': item.product_id,
                    'product_name': item.name,
                    'category': item.category,
                    'quantity_sold': qty,
                    'unit_price': item.price,
                    'total': total,
                    'sale_date': sale_date
                }
                self.sales.append(sale)
                print(f'{item.name} x {qty} = {total}')
        self.save_sales()
        self.save_products()
        print(f'\n Grand Total: {grand_total}')

    def load_sales(self):
        with open('sales.json', 'r') as file:
            self.sales = json.load(file)

    def save_sales(self):
        with open('sales.json', 'w') as file:
            json.dump(self.sales, file, indent=4)

    def view_sales(self):
        print(self.sales)

    def save_products(self):
        products = []

        for item in self.shop:
            product = {
                'name': item.name,
                'price': item.price,
                'quantity': item.quantity,
                'category': item.category,
                'product_id': item.product_id
            }

            products.append(product)

        with open('product.json', 'w') as file:
            json.dump(products, file, indent=4)


    def load_products(self):
        with open('product.json', 'r') as file:
            products = json.load(file)

            for item in products:
                product = Product(
                    item['name'],
                    item['price'],
                    item['quantity'],
                    item['category'],
                    item['product_id']
                ) 
                self.shop.append(product)


    def owner_menu(self):
        while True:
            print('1. Add Product')
            print('2. View Product')
            print('3. Edit Product')
            print('4. Remove Product')
            print('5. Restock Product')
            print('6. View Sales')
            
            print('___Filter using number___')
            
            try:
                choice = int(input('Enter Choice:'))
            except ValueError:
                print('Filter using numbers (e.g 2 or 5)')
                continue

            if choice == 1:
                self.add_product()
            elif choice == 2:
                self.view_product()
            elif choice == 3:
                self.edit_product()
            elif choice == 4:
                self.remove_product()
            elif choice == 5:
                self.restock()
            elif choice == 6:
                self.view_sales()
            elif choice == 7:
                print('Goodbye...')
                break

    def user_menu(self):
        # print('what would you love to purchase?')
        print('1. Add Product')
        print('2. Exit')
        try:
            choice = int(input('Enter Choice:'))
        except ValueError:
            print('Filter using numbers (e.g 2 or 5)')   
        if choice == 1:
            self.sell_product()
        elif choice == 2:
            print('Goodbye...')
            return  