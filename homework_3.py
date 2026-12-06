TRIP_COST = 20  # стоимость одной поездки


class TransportCard:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Баланс не может быть отрицательным")
        self.__owner = owner  # приватный владелец
        self.__balance = balance  # приватный баланс

    def get_owner(self):
        return self.__owner

    def get_balance(self):
        return self.__balance

    def add_money(self, amount):
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")
        self.__balance += amount
        print(f"Карта {self.__owner}: пополнение на {amount}. Баланс: {self.__balance}")

    def pay_for_trip(self):
        if self.__balance < TRIP_COST:
            raise ValueError(f"Карта {self.__owner}: недостаточно средств")
        self.__balance -= TRIP_COST
        print(f"Карта {self.__owner}: оплата поездки {TRIP_COST}. Баланс: {self.__balance}")


card1 = TransportCard("Бекчоро", 100)
card2 = TransportCard("Айжан", 30)

card1.add_money(50)
card1.pay_for_trip()

# демонстрация ошибки 1: некорректное пополнение
try:
    card1.add_money(-10)
except ValueError as e:
    print(e)

# демонстрация ошибки 2: некорректный баланс при создании
try:
    TransportCard("Тест", -5)
except ValueError as e:
    print(e)

# демонстрация ошибки 3: недостаточно средств (отдельный блок, не внутри except)
try:
    card2.pay_for_trip()
    card2.pay_for_trip()
except ValueError as e:
    print(e)
