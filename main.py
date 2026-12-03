
products = {
    'Lucky Me Pancit Canton': 15.00,
    'Coca-Cola': 20.00,
    'Piattos': 18.00
}


class Inventory:
    def __init__(self, products):
        self.products = products

    def view_products(self):
        while True:
            print('\n===== TindaKo Inventory =====\n')

            for number, (product, price) in enumerate(
                self.products.items(), start=1
            ):
                print(f'{number}. {product} - ₱{price:.2f}')

            manage = input('\nDo you want to add a new product? (Yes/No): ').strip().lower()

            if manage == 'yes':
                self.add_product()
            elif manage == 'no':
                while True:
                    update = input("\nDo you want to update an existing product's price?(Yes/No): ").strip().lower()
                    if update == 'yes':
                        self.update_product()
                        break
                    elif update == 'no':
                        print("\nThank you.")
                        break
                    else:
                        print("\nEnter a proper answer.")
                        continue
                break   
            else:
                print('\nPlease enter a proper answer.')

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
                self.view_products()
            elif action == 2:
                print('New Transaction: Coming soon!')
            elif action == 3:
                print('View Transactions: Coming soon!')
            elif action == 4:
                print('Daily Sales Report: Coming soon!')
            elif action == 5:
                print('Thank you for using TindaKo!')
                break
            else:
                print('\nPlease enter a number from 1 to 5.')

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
      





inventory = Inventory(products)
inventory.main()


