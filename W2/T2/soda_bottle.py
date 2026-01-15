class SodaBottle:

    def __init__(self, brand: str, volume: float) -> None:
        self.brand = brand
        self.volume = volume
        return None

    def serialize(self) -> str:
        brand: str = self.brand
        volume: str = str(self.volume)
        string = ";".join((brand, volume))
        return string

    @staticmethod
    def deserialize(string: str) -> "SodaBottle":
        deserialized = string.split(";")
        bottle = SodaBottle(str(deserialized[0]), float(deserialized[1]))
        return bottle
