class Instrumento:
    def tocar(self):
        return "Tocando um instrumento..."


class Violao(Instrumento):
    def tocar(self):
        return "Dedilhando as cordas do violão."


class Bateria(Instrumento):
    def tocar(self):
        return "Batendo nos tambores da bateria."


for instrumento in (Violao(), Bateria()):
    print(instrumento.tocar())
