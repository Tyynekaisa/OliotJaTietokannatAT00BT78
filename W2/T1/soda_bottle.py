class SodaBottle:

    def __init__(self, brand: str, volume: float) -> None:
        self.__brand = brand
        self.__volume = volume
        return None

    def serialize(self) -> str:
        brand: str = self.__brand
        volume: str = str(self.__volume)
        string = ";".join((brand, volume))
        return string
