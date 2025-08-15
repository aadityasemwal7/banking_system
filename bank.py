class Bank:
    def __init__(self):
        self.accounts = {}
        self.customers = {}
        self.transactions = []
        self.next_customer_id = 1
        self.next_account_number = 1001
        self.next_transaction_id = 1

    def add_customer(self, name, address, phone):
        customer_id = self.next_customer_id
        customer = Customer(customer_id, name, address, phone)
        self.customers[customer_id] = customer
        self.next_customer_id += 1
        print(f"Customer created with ID: {customer_id}")
        return customer

    def add_account(self, customer_id, initial_balance=0.0):
        if customer_id not in self.customers:
            print("Customer ID not found.")
            return None
        account_number = self.next_account_number
        account = Account(account_number, customer_id, initial_balance)
        self.accounts[account_number] = account
        self.customers[customer_id].add_account(account)
        self.next_account_number += 1
        print(f"Account created with Account Number: {account_number}")
        return account

    def get_customer(self, customer_id):
        return self.customers.get(customer_id)

    def get_account(self, account_number):
        return self.accounts.get(account_number)

    def deposit(self, account_number, amount):
        account = self.get_account(account_number)
        if account and amount > 0:
            account.deposit(amount)
            transaction = Transaction(self.next_transaction_id, account_number, 'deposit', amount)
            self.transactions.append(transaction)
            self.next_transaction_id += 1
            print("Deposit successful.")
        else:
            print("Invalid account or amount.")

    def withdraw(self, account_number, amount):
        account = self.get_account(account_number)
        if account and account.withdraw(amount):
            transaction = Transaction(self.next_transaction_id, account_number, 'withdraw', amount)
            self.transactions.append(transaction)
            self.next_transaction_id += 1
            print("Withdrawal successful.")
        else:
            print("Invalid account or insufficient funds.")

    def transfer(self, from_account_number, to_account_number, amount):
        from_account = self.get_account(from_account_number)
        to_account = self.get_account(to_account_number)
        if from_account and to_account and from_account.withdraw(amount):
            to_account.deposit(amount)
            transaction = Transaction(self.next_transaction_id, from_account_number, 'transfer', amount, to_account_number)
            self.transactions.append(transaction)
            self.next_transaction_id += 1
            print("Transfer successful.")
        else:
            print("Transfer failed. Check account numbers and balance.")

    def show_transactions(self, account_number):
        for txn in self.transactions:
            if txn.account_number == account_number or txn.target_account == account_number:
                print(txn)

class Account:
    def __init__(self, account_number, customer_id, balance=0.0):
        self.account_number = account_number
        self.customer_id = customer_id
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            return True
        return False

    def get_balance(self):
        return self.balance

class Customer:
    def __init__(self, customer_id, name, address, phone):
        self.id = customer_id
        self.name = name
        self.address = address
        self.phone = phone
        self.accounts = []

    def add_account(self, account):
        if account.account_number not in self.accounts:
            self.accounts.append(account.account_number)
        else:
            raise ValueError("Account already exists for this customer.")

    def get_accounts(self):
        return self.accounts

class Transaction:
    def __init__(self, transaction_id, account_number, transaction_type, amount, target_account=None):
        self.transaction_id = transaction_id
        self.account_number = account_number
        self.transaction_type = transaction_type  # 'deposit', 'withdraw', 'transfer'
        self.amount = amount
        self.target_account = target_account  # For transfers
        from datetime import datetime
        self.timestamp = datetime.now()

    def __str__(self):
        if self.transaction_type == 'transfer':
            return (f"{self.timestamp} | {self.transaction_type.title()} | "
                    f"From: {self.account_number} To: {self.target_account} | Amount: {self.amount}")
        else:
            return (f"{self.timestamp} | {self.transaction_type.title()} | "
                    f"Account: {self.account_number} | Amount: {self.amount}")

if __name__ == "__main__":
    bank = Bank()
    while True:
        print("\n--- Banking Management System ---")
        print("1. Add Customer")
        print("2. Add Account")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Transfer")
        print("6. Show Transactions")
        print("7. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter customer name: ")
            address = input("Enter customer address: ")
            phone = input("Enter customer phone: ")
            bank.add_customer(name, address, phone)
        elif choice == "2":
            customer_id = int(input("Enter customer ID: "))
            initial_balance = float(input("Enter initial balance: "))
            bank.add_account(customer_id, initial_balance)
        elif choice == "3":
            account_number = int(input("Enter account number: "))
            amount = float(input("Enter deposit amount: "))
            bank.deposit(account_number, amount)
        elif choice == "4":
            account_number = int(input("Enter account number: "))
            amount = float(input("Enter withdrawal amount: "))
            bank.withdraw(account_number, amount)
        elif choice == "5":
            from_account = int(input("Enter your account number: "))
            to_account = int(input("Enter target account number: "))
            amount = float(input("Enter transfer amount: "))
            bank.transfer(from_account, to_account, amount)
        elif choice == "6":
            account_number = int(input("Enter account number to view transactions: "))
            bank.show_transactions(account_number)
        elif choice == "7":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")