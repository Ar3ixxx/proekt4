class Bank:
    def __init__(self, name):
        self.name = name
        self.total_money = 0

    def deposit(self, amount):
        self.total_money += amount
        print(f"Банк отримав {amount} грн. Всього в банку: {self.total_money} грн")

    def withdraw(self, amount):
        if amount <= self.total_money:
            self.total_money -= amount
            print(f"З банку знято {amount} грн. Залишок: {self.total_money} грн")
            return amount
        else:
            print("Недостатньо коштів у банку!")
            return 0


class Client:
    def __init__(self, name, money, bank):
        self.name = name
        self.money = money
        self.bank = bank

    def put_money_in_bank(self, amount):
        if amount <= self.money:
            self.money -= amount
            self.bank.deposit(amount)
            print(f"{self.name} поклав {amount} грн у банк")
        else:
            print("У клієнта недостатньо грошей!")

    def take_money_from_bank(self, amount):
        received = self.bank.withdraw(amount)
        self.money += received
        print(f"{self.name} зняв {received} грн з банку")


bank = Bank("ПриватБанк")
client = Client("Іван", 1000, bank)

client.put_money_in_bank(500)
client.take_money_from_bank(200)
