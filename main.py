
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

            manage = input(
                '\nDo you want to add a new product? (Yes/No): '
            ).lower()

            if manage == 'yes':
                self.add_product()
            elif manage == 'no':
                print('Thank you.')
                break
            else:
                print('Please enter a proper answer.')

    def add_product(self):
        name = input('\nPlease enter your product: ').strip()

        if not name:
            print('Product name cannot be empty.')
            return

        while True:
            try:
                price = float(input("\nPlease enter your product's price: "))

                if price <= 0:
                    print('Invalid input. Price must be greater than zero.')
                else:
                    break

            except ValueError:
                print('Invalid input. Please enter a number.')

        if name in self.products:
            print(f'{name} already exists in the inventory.')
        else:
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
                print('Please enter a valid number.')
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
                print('Please enter a number from 1 to 5.')


inventory = Inventory(products)
inventory.main()
