from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self):
        pass

    @abstractmethod
    def receipt(self):
        pass


class GPay(Payment):
    def pay(self):
        print("Payment done through GPay")

    def receipt(self):
        print("GPay receipt generated")


class CreditCard(Payment):
    def pay(self):
        print("Payment done through Credit Card")

    def receipt(self):
        print("Credit Card receipt generated")


g1 = GPay()
g1.pay()
g1.receipt()

c1 = CreditCard()
c1.pay()
c1.receipt()