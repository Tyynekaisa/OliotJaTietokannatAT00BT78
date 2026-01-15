class CoinAcceptor:
    __amount: int
    __value: float

    def __init__(self, amount: int, value: float) -> None:
        self.__amount = amount
        self.__value = value
        return None

    def insertCoin(self, value: float) -> None:
        self.__value += value
        self.__amount += 1
        return None

    def getAmount(self) -> int:
        amount = self.__amount
        return amount

    def getValue(self) -> float:
        value = self.__value
        return value

    def returnCoins(self) -> tuple:
        returnedAmount = self.__amount
        returnedValue = self.__value
        self.__amount = 0
        self.__value = 0
        returned = (returnedAmount, returnedValue)
        return returned
