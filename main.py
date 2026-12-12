
products = {
    'Lucky Me Pancit Canton': 15.00,
    'Coca-Cola': 20.00,
    'Piattos': 18.00
}


class Inventory:
    
    def __init__(self, products):
        self.products = products
        self.transactions = []

    def main(self):
        while True:
            print('\n===== Welcome to TindaKo =====\n')

            try:
                action = int(input(
                    '1. Manage Products\n'
                    '2. New Transaction\n'
                    '3. View Transactions\n'
                    '4. Daily Sales Report\n'
                    '5. Exit\n\n'
                    'Please enter a number: '
                ))

            except ValueError:
                print('\nPlease enter a valid number.')
                continue

            if action == 1:
                self.manage_menu()
            elif action == 2:
                self.new_transaction()
            elif action == 3:
                self.view_transactions()
            elif action == 4:
                self.daily_sales_report()
            elif action == 5:
                print('Thank you for using TindaKo!')
                break
            else:
                print('\nPlease enter a number from 1 to 5.')

    def manage_menu(self):
        while True:
            print('\n===== Manage Products =====\n')

            try:
                manage = int(input(
                    '1. View Products\n'
                    '2. Add Product\n'
                    '3. Update Product Price\n'
                    '4. Delete Product\n'
                    '5. Back to Main Menu\n\n'
                    'Please enter a number: '

                ))
            
            except ValueError:
                print('\nPlease enter a number.')
                continue
        
            if manage == 1:
                self.view_products()
            elif manage == 2:
                self.add_product()
            elif manage == 3:
                self.update_product()
            elif manage == 4:
                self.delete_product()
            elif manage == 5:
                break
            else:
                 print('Enter number from 1-5.')

    def view_products(self):
        print('\n===== TindaKo Inventory =====\n')

        for number, (product, price) in enumerate(
            self.products.items(), start=1):
            print(f'{number}. {product} - ₱{price:.2f}')



    def add_product(self):
        name = input('\nPlease enter your product: ').strip().title()

        if not name:
            print('\nProduct name cannot be empty.')
            return

        if name in self.products:
            print(f'\n{name} already exists in the inventory.')
            return

        while True:
            try:
                price = float(input("\nPlease enter your product's price: "))

                if price <= 0:
                    print('\nInvalid input. Price must be greater than zero.')
                else:
                    break

            except ValueError:
                print('\nInvalid input. Please enter a number.')

        
        self.products[name] = price
        print(f'\n{name} has been added!')


    def update_product(self):
        name = input('\nEnter the product name to update: ').strip().title()
        if name in self.products:
            current = self.products[name] 
            print(f'\nCurrent price: ₱{current:.2f}')
            while True:
                try:
                     new_price = float(input('\nEnter new price: '))
                     if new_price <= 0:
                        print('\nPlease enter a valid price.')
                     else:
                        self.products[name] = new_price
                        print(f"\n{name}'s price has been updated.")
                        break
                except ValueError:
                    print('\nInvalid price.')
        else:
            print('\nProduct is not in inventory.')
      

    def delete_product(self):
        print('\n===== Delete Product =====\n')

        while True:
            delete = input('Enter product name: ').strip().title()

            if delete in self.products:
                s_delete = input(f'\nAre you sure you want to delete {delete}? (Yes/No): ').strip().lower()

                if s_delete == 'yes':
                    self.products.pop(delete)
                    print(f'\n{delete} has been removed from inventory.\n')
                    return 
                
                elif s_delete == 'no':
                    print('\nDeletion cancelled.')
                    return 
                
                else:
                    print('\nEnter a valid answer.')
            else:
                print("\nProduct doesn't exist.")
                return

    def new_transaction(self):
        
        if not self.products:
            print('No products available.')
            return
        
        self.view_products()
        
        print('\n===== New Transaction =====\n')
        cart = {}
        while True:
           
            item = input('\nEnter product: ').strip().title()

            if item in self.products:
                try:
                    quantity = int(input('\nEnter quantity of product/s: '))
                    if quantity <= 0:
                        print('\nQuantity must be greater than zero.')
                        continue
                    else:
                        amount = quantity * self.products[item]
                        print(f'\nPrice: ₱{self.products[item]:.2f}\nQuantity: {quantity}\nSubtotal: {amount:.2f}')

                        if item in cart:
                            cart[item]['quantity'] += quantity
                        else:
                            cart[item] = {
                                'quantity': quantity,
                                'price': self.products[item]
                            }
                        while True:
                            again = input('\nAdd another product? (Yes/No): ').strip().lower()
                            if again == 'yes':
                                break
                            elif again == 'no':
                                total = 0

                                for item, details in cart.items():
                                    subtotal = details['quantity'] * details['price']
                                    total += subtotal
                                   
                                print(f'\nTotal bill: ₱{total:.2f}')

                                while True:

                                    try:
                                        payment = float(input('\nEnter payment amount: '))

                                        if payment >= total:
                                            change = payment - total

                                            transaction = {
                                                            'cart': cart,
                                                            'total': total,
                                                            'payment': payment,
                                                            'change': change
                                                        }

                                            self.transactions.append(transaction)
                                        
                                            print(f'\nChange is:  ₱{change:.2f}')
                                            self.print_receipt(cart, total, payment)
                                            return
                                        else:
                                            print('Not enough.')


                                    except ValueError:
                                        print('Input a number.')
                                
                                
                            else:
                                print('\nPlease enter yes or no.')
                                
                            
                except ValueError:
                    print('\nPlease enter a number.')

            else:
                print('\nProduct not found.')    

    def print_receipt(self, cart, total, payment):
        print('\n===== TindaKo Receipt =====\n')

        for item, details in cart.items():
            quantity = details['quantity']
            price = details['price']

            subtotal = quantity * price

            print(f'{item} x{quantity} - ₱{subtotal:.2f}')

        print('-----------------------------')
        print(f'Total: ₱{total:.2f}')
        print(f'Payment: ₱{payment:.2f}')
        print(f'Change: ₱{payment - total:.2f}')
        print('\nThank you for shopping!')

    def view_transactions(self):
        if not self.transactions:
            print('\nNo recorded transactions.\n')
        else:
            print('===== Transaction History =====\n')
            for number, transaction in enumerate(self.transactions, start=1):
                print(f"\n\nTransaction #{number}\n\n")

                for item, details in transaction['cart'].items():
                    quantity = details['quantity']
                    price = details['price']
                    subtotal = quantity * price

                    print(f'{item} x{quantity} - ₱{subtotal:.2f}')

                print(f"Total: ₱{transaction['total']:.2f}\n"
                        f"Payment: ₱{transaction['payment']:.2f}\n"
                        f"Change: ₱{transaction['change']:.2f}\n")

    def daily_sales_report(self):
        if not self.transactions:
            print('\nNo sales recorded yet.\n')
        else:
            total_sales = 0
            total_products = 0
            total_payments = 0

            for transaction in self.transactions:
                total_sales += transaction['total']
                total_payments += transaction['payment']
                
                for item, details in transaction['cart'].items():
                    total_products += details['quantity']
                    

            print('\n===== TindaKo Daily Sales Report =====\n\n')
            print(f'Total number of transactions: {len(self.transactions)}')
            print(f'Total products sold: {total_products}')
            print(f'Total payments: ₱{total_payments:.2f}')
            print(f'Total sales for today: ₱{total_sales:.2f}')

inventory = Inventory(products)
inventory.main()


