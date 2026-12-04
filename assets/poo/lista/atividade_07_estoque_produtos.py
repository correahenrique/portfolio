from atividade_02_produto import Produto

produto1 = Produto("Caneta", 2.50, 100)
produto2 = Produto("Caderno", 18.90, 40)
produto3 = Produto("Mochila", 120.00, 10)

for produto in (produto1, produto2, produto3):
    print(f"{produto.nome}: R$ {produto.valor_total_estoque():.2f} em estoque")
