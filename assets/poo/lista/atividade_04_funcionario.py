class Funcionario:
    def __init__(self, nome, cargo, salario):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario

    def promover(self, novo_cargo, novo_salario):
        self.cargo = novo_cargo
        self.salario = novo_salario
