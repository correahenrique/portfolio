class Cargo:
    def __init__(self, salario_base):
        self.salario_base = salario_base

    def calcular_bonus(self):
        return 0


class Desenvolvedor(Cargo):
    def calcular_bonus(self):
        return self.salario_base * 0.10


class Gerente(Cargo):
    def calcular_bonus(self):
        return self.salario_base * 0.20


for cargo in (Desenvolvedor(5000), Gerente(8000)):
    print(f"{type(cargo).__name__}: bônus de R$ {cargo.calcular_bonus():.2f}")
