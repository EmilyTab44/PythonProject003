class BankAccount:
    def __init__(self, owner, number, balance):
        self.owner = owner
        self.number = number
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print(self.owner, "поповнив рахунок на", amount, "грн")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Недостатньо грошей на рахунку!")
        else:
            self.balance = self.balance - amount
            print(self.owner, "зняв(ла)", amount, "грн")

    def __str__(self):
        return f"{self.owner} | Рахунок: {self.number} | Баланс: {self.balance} грн"


class Bank:
    def __init__(self, account1, account2):
        self.account1 = account1
        self.account2 = account2

    def transfer(self, from_acc, to_acc, amount):
        if from_acc.balance < amount:
            print("Недостатньо коштів для переказу!")
        else:
            from_acc.balance = from_acc.balance - amount
            to_acc.balance = to_acc.balance + amount
            print("Переказано", amount, "грн")


acc1 = BankAccount("Чайлд", "1", 300000000)
acc2 = BankAccount("Джунлі", "2", 0)

bank = Bank(acc1, acc2)

day = 1
while True:
    print("день", day)
    action = input("Виберіть дію deposit/withdraw/transfer: ")

    if action == "deposit":
        who = input("Кому поповнити? (1/2): ")
        amount = int(input("Сума: "))
        if who == "1":
            acc1.deposit(amount)
        else:
            acc2.deposit(amount)

    elif action == "withdraw":
        who = input("Хто знімає? (1/2): ")
        amount = int(input("Сума: "))
        if who == "1":
            acc1.withdraw(amount)
        else:
            acc2.withdraw(amount)

    elif action == "transfer":
        direction = input("Переказати від 1 до 2 або від 2 до 1? ")
        amount = int(input("Сума: "))
        if direction == "1->2":
            bank.transfer(acc1, acc2, amount)
        else:
            bank.transfer(acc2, acc1, amount)

    else:
        print("вкажіть правильно")
        continue

    print(acc1)
    print(acc2)

    day += 1
