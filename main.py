1
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} summa balansga qo'shildi")

    def withdraw(self, amount):
            self.balance -= amount
            print("Summabalansdan yechildi")

    def info(self):
        print(f"Egasi: {self.owner}, balansi: {self.balance}")


acc = BankAccount("Ali", 1000)
acc.info()

acc.deposit(55000)
acc.info()

acc.withdraw(23000)
acc.info()


#2
class OnlineShop:
    def __init__(self, product_name, price, quantity):
        self.product_name = product_name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        total = self.price * self.quantity
        print(f"Jami: {total} so'm")

    def apply_discount(self, percent):
        total = self.price * self.quantity
        discounted = total * (1 - percent / 100)
        print(f"Chegirmadan keyin: {int(discounted)} so'm")



shop = OnlineShop("Telefon", 10000, 3)

shop.total_price()
shop.apply_discount(10)


#3
class StudentGrade:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def check_pass(self):
        if self.grade >= 60:
            print(f"{self.name} o'tdi")
        else:
            print(f"{self.name} yiqildi")

    def info(self):
        print(f"Ism: {self.name}, Baho: {self.grade}")



s1= StudentGrade("Ali", 34)

s1.info()
s1.check_pass()


#4
class CarFuel:
    def __init__(self, model, fuel):
        self.model = model
        self.fuel = fuel

    def drive(self, km):
        self.fuel -= km
        print(f"{km} yurildi, yoqilg'i: {self.fuel}L")

    def refuel(self, amount):
        self.fuel += amount
        print(f"Yoqilg'i to'ldirildi: {self.fuel}L")


car = CarFuel("Cobalt", 30)

car.drive(10)
car.refuel(10)


#5
class PasswordManager:
    def __init__(self, password):
        self.password = password

    def check_strength(self):
        if len(self.password) >= 6:
            print("Kuchli parol")
        else:
            print("Zaif parol")

    def change(self, new_password):
        self.password = new_password
        print("Parol o‘zgartirildi")


p1 = PasswordManager("123")

p1.check_strength()
p1.change("123456")
p1.check_strength()
