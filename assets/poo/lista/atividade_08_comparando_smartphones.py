from atividade_03_smartphone import Smartphone

celular1 = Smartphone("Samsung", "Galaxy S23", 3900)
celular2 = Smartphone("Motorola", "Moto G54", 5000)

celular1.carregar(30)
celular2.carregar(60)

for celular in (celular1, celular2):
    print(f"Marca: {celular.marca} | Modelo: {celular.modelo} | Bateria: {celular.capacidade_bateria} mAh")
