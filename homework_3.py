TRIP_COST = 20  # стоимость одной поездки


class TransportCard:
    def __init__(self, owner):
        self.__owner = owner  # приватный владелец
        self.__balance = 0  # приватный баланс, изначально 0

    def get_owner(self):
        return self.__owner

    def get_balance(self):
        return self.__balance

    def add_money(self, amount):
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")
        self.__balance += amount

    def pay_for_trip(self):
        if self.__balance < TRIP_COST:
            raise ValueError("Недостаточно средств на карте")
        self.__balance -= TRIP_COST


card1 = TransportCard("Иван")
card2 = TransportCard("Айсулуу")

card1.add_money(100)
card2.add_money(30)

card1.pay_for_trip()
card1.pay_for_trip()
card2.pay_for_trip()

print(f"Владелец: {card1.get_owner()}, баланс: {card1.get_balance()}")
print(f"Владелец: {card2.get_owner()}, баланс: {card2.get_balance()}")

# демонстрация ошибки: недостаточно средств
try:
    card2.pay_for_trip()
    card2.pay_for_trip()
except ValueError as error:
    print(error)

# демонстрация ошибки: отрицательная сумма пополнения
try:
    card1.add_money(-50)
except ValueError as error:
    print(error)