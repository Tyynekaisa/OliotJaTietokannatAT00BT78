class FileHandler:
    def __init__(self, source: str, destination: str):
        self.source = source
        self.destination = destination

    def copyFile(self) -> None:
        filehandle1 = open(self.source, 'rb')
        data = filehandle1.read()
        filehandle2 = open(self.destination, 'wb')
        filehandle2.write(data)
        filehandle1.close()
        filehandle2.close()
        return None
