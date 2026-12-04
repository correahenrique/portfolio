from atividade_04_funcionario import Funcionario

func = Funcionario("Carlos", "Analista Júnior", 3000.00)
print(f"Antes: {func.nome} | {func.cargo} | R$ {func.salario:.2f}")

func.promover("Analista Pleno", 4500.00)
print(f"Depois: {func.nome} | {func.cargo} | R$ {func.salario:.2f}")
