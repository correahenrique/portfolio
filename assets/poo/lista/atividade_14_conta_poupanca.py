class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo


class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, saldo, taxa_rendimento):
        super().__init__(titular, saldo)
        self.taxa_rendimento = taxa_rendimento

    def aplicar_rendimento(self):
        self.saldo += self.saldo * self.taxa_rendimento


conta = ContaPoupanca("Henrique", 1000.00, 0.05)
print(f"Saldo antes: R$ {conta.saldo:.2f}")
conta.aplicar_rendimento()
print(f"Saldo depois do rendimento: R$ {conta.saldo:.2f}")
