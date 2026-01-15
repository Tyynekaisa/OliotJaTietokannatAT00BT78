class CoinAcceptor:
    __amount: int
    __value: float

    def __init__(self, amount: int) -> None:
        self.__amount = amount
        return None

    def insertCoin(self) -> None:
        self.__amount += 1
        return None

    def getAmount(self) -> int:
        amount = self.__amount
        return amount

    def returnCoins(self) -> int:
        returned = self.__amount
        self.__amount = 0
        return returned
