class GiftCard:
    def __init__(self, owner):
        self.__owner = owner
        self.__balance = 0.0

    def get_balance(self):
        return self.__balance

    def reload(self, amount):
        if amount > 0:
            self.__balance += amount

    def spend(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient gift card balance!")


# Testing
card = GiftCard("Jordan")

card.reload(50)      # Add $50
card.spend(75)       # Not enough balance
card.spend(20)       # Spend $20

print("Final Balance: $", card.get_balance())

# Verify direct access raises an AttributeError
try:
    print(card.__balance)
except AttributeError as e:
    print("AttributeError:", e)