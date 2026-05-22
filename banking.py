class Banking:
    def __init__(self, user_name, initial_balance):
        self.name = user_name
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return amount

    def get_balance(self):
        return self.balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return amount
        else:
            return "Insufficient Balance"


print('Welcome to Ostad Bank')
print('---------------------')

name, balance = input(
    'Your Name & Initial Balance (comma separated): '
).split(',')

balance = int(balance)

account = Banking(name, balance)

while True:
    print('1. Check Balance')
    print('2. Withdraw Money')
    print('3. Deposit Money')
    print('4. Exit')

    op = int(input('Select an Option: '))

    if op == 1:
        print(f'Your Balance is {account.get_balance()} taka')

    elif op == 2:
        amount = int(input("Withdraw Amount: "))
        result = account.withdraw(amount)
        print(result)

    elif op == 3:
        amount = int(input("Deposit Amount: "))
        account.deposit(amount)
        print('Deposit Successful')

    elif op == 4:
        print('Thanks for using our bank')
        break

    else:
        print('Wrong input... please choose correct option')
