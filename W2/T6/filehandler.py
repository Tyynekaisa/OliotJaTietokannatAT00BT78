class FileHandler:

    def readFile() -> list[str]:
        rows: list[str] = []
        filehandle = open("inventory.txt", 'r', encoding="UTF-8")
        row = filehandle.readline()
        while row != "":
            rows.append(row.rstrip("\n"))
            row = filehandle.readline()
        filehandle.close()
        return rows

    def writeToFile(rows: list[str]) -> None:
        filehandle = open("inventory.txt", 'w', encoding="UTF-8")
        for row in rows:
            filehandle.write(row + "\n")
        filehandle.close()
