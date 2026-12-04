class Produto:
    def __init__(self, id_produto, nome, categoria, preco, quantidade):
        self._id = id_produto
        self._nome = nome
        self._categoria = categoria
        self._preco = preco
        self._quantidade = quantidade

    #getters e setters
    def get_id(self):
        return self._id

    def set_id(self, id_produto):
        self._id = id_produto

    def get_nome(self):
        return self._nome

    def set_nome(self, nome):
        self._nome = nome

    def get_categoria(self):
        return self._categoria

    def set_categoria(self, categoria):
        self._categoria = categoria

    def get_preco(self):
        return self._preco

    def set_preco(self, preco):
        if preco >= 0:
            self._preco = preco
        else:
            raise ValueError("O preço não pode ser negativo.")

    def get_quantidade(self):
        return self._quantidade

    def set_quantidade(self, quantidade):
        if quantidade >= 0:
            self._quantidade = quantidade
        else:
            raise ValueError("A quantidade não pode ser negativa.")

    def atualizar_quantidade(self, qtd):
        """Atualiza a quantidade somando ou subtraindo do estoque"""
        nova_qtd = self._quantidade + qtd
        if nova_qtd < 0:
            raise ValueError("Estoque insuficiente!")
        self._quantidade = nova_qtd

    def __str__(self):
        return f"{self._nome} | {self._categoria} | R$ {self._preco:.2f} | Estoque: {self._quantidade}"


class MovimentacaoEstoque:
    def __init__(self, codigo, produto, quantidade):
        self._codigo = codigo
        self._produto = produto  #recebe o objeto de produto
        self._quantidade = quantidade

    def get_codigo(self):
        return self._codigo

    def get_produto(self):
        return self._produto

    def get_quantidade(self):
        return self._quantidade

    def processar(self):
        pass

    def __str__(self):
        return f"Movimentação {self._codigo} - Produto: {self._produto.get_nome()} - Qtd: {self._quantidade}"


class EntradaEstoque(MovimentacaoEstoque):
    def __init__(self, codigo, produto, quantidade):
        super().__init__(codigo, produto, quantidade)

    def processar(self):
        self._produto.atualizar_quantidade(self._quantidade)
        return f"Entrada de {self._quantidade} unidades no produto {self._produto.get_nome()}."


class SaidaEstoque(MovimentacaoEstoque):
    def __init__(self, codigo, produto, quantidade):
        super().__init__(codigo, produto, quantidade)

    def processar(self):
        self._produto.atualizar_quantidade(-self._quantidade)
        return f"Saída de {self._quantidade} unidades do produto {self._produto.get_nome()}."