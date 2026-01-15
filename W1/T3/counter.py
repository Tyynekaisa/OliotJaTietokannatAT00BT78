class Counter:
    __count: int

    def __init__(self, value: int) -> None:
        self.__count = value
        return None

    def addCount(self) -> None:
        self.__count += 1
        return None

    def getCount(self) -> int:
        count = self.__count
        return count

    def zeroCount(self) -> None:
        self.__count = 0
        return None
