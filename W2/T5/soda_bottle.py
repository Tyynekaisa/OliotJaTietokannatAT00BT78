class SodaBottle:

    def __init__(self, brand: str, volume: float) -> None:
        self.__brand = brand
        self.__volume = volume
        return None

    def __str__(self) -> str:
        printing = "  brand - " + self.__brand + "\n  volume - " + str(self.__volume)
        return printing

    def serialize(self) -> str:
        brand: str = self.__brand
        volume: str = str(self.__volume)
        string = ";".join((brand, volume))
        return string
