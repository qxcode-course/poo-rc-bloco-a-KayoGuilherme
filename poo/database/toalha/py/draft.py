class Towel:
    def __init__(self, color: str, size: str):  # construtor
        self.color: str = color
        self.size: str = size
        self.wetness: int = 0

    def dry(self, amount: int) -> None:
        self.wetness += amount
        if self.wetness >= self.isMaxWetness():
            self.wetness = self.isMaxWetness()
            print("toalha saturada, ensopada, pingando")

    def wringOut(self):
        self.wetness = 0

    def isMaxWetness(self) -> int:
        if self.size == "P":  # early return
            return 10
        if self.size == "M":
            return 20
        if self.size == "G":
            return 30
        return 0  # default return

    def __str__(self) -> str:  # toString
        return f"Color:{self.color}, Size:{self.size}, Wet:{self.wetness}"


def main():
    towel: Towel = Towel("", "")
    while True:
        try:
            line: str = input()
        except EOFError:
            break  # se não houver mais entrada (ex: fim do arquivo), encerra

        if not line.strip():  # ignora linhas vazias
            continue

        args: list[str] = line.strip().split(" ")

        if args[0] == "end":
            break
        elif args[0] == "criar":  # color size
            if len(args) < 3:
                print("fail: uso correto: criar <cor> <tamanho>")
                continue
            color: str = args[1]
            size: str = args[2]
            towel = Towel(color, size)
        elif args[0] == "dry":
            if len(args) < 2:
                print("fail: uso correto: dry <quantidade>")
                continue
            amount: int = int(args[1])
            towel.dry(amount)
        elif args[0] == "mostrar":
            print(towel)
        else:
            print("fail: comando não encontrado")


if __name__ == "__main__":
    main()
