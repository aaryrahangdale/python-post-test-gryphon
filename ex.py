class bankaccount:

    def __init__(self):
        self.__balance = 10000

    def deposit(self, amount):
        self.__balance += amount
        print("new balance =", self.__balance)

    def withdraw(self, amount):
        if amount > self.__balance:
            print("insufficient!")
        else:
            self.__balance -= amount
            print("remaining balance =", self.__balance)

    def get_balance(self):
        print("current balance =", self.__balance)


# Object 1
acc1 = bankaccount()
acc1.deposit(2000)
acc1.withdraw(500)
acc1.get_balance()

# Object 2
acc2 = bankaccount()
acc2.deposit(3000)
acc2.withdraw(15000)
acc2.get_balance() 
