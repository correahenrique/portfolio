import customtkinter as ctk
from tkinter import messagebox
from classes import Produto, EntradaEstoque, SaidaEstoque

#visual
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class AgilApp(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.title("Mini AGIL — Gerenciamento de Produtos")
        self.geometry("700x600")
        self.resizable(False, False)

        #dados
        self.produtos = []
        self.produto_selecionado_index = None
        self.proximo_id = 1

        self.criar_componentes() #cria a interface

    def criar_componentes(self):
        #titulo
        titulo_label = ctk.CTkLabel(self, text="AGIL - Gerenciamento de Produtos", font=ctk.CTkFont(size=20, weight="bold"))
        titulo_label.pack(pady=15)

        #formulario
        form_frame = ctk.CTkFrame(self)
        form_frame.pack(padx=20, pady=10, fill="x")

        #campo do nome do produto
        ctk.CTkLabel(form_frame, text="Nome do Produto:").grid(row=0, column=0, padx=10, pady=8, sticky="w")
        self.entry_nome = ctk.CTkEntry(form_frame, width=200)
        self.entry_nome.grid(row=0, column=1, padx=10, pady=8)

        #campo da categoria
        ctk.CTkLabel(form_frame, text="Categoria:").grid(row=0, column=2, padx=10, pady=8, sticky="w")
        self.entry_categoria = ctk.CTkEntry(form_frame, width=200)
        self.entry_categoria.grid(row=0, column=3, padx=10, pady=8)

        #campo do preco
        ctk.CTkLabel(form_frame, text="Preço (R$):").grid(row=1, column=0, padx=10, pady=8, sticky="w")
        self.entry_preco = ctk.CTkEntry(form_frame, width=200)
        self.entry_preco.grid(row=1, column=1, padx=10, pady=8)

        #campo da quantidade
        ctk.CTkLabel(form_frame, text="Quantidade Estoque:").grid(row=1, column=2, padx=10, pady=8, sticky="w")
        self.entry_quantidade = ctk.CTkEntry(form_frame, width=200)
        self.entry_quantidade.grid(row=1, column=3, padx=10, pady=8)

        #botoes
        botoes_frame = ctk.CTkFrame(self, fg_color="transparent")
        botoes_frame.pack(pady=10)

        self.btn_adicionar = ctk.CTkButton(botoes_frame, text="Adicionar", fg_color="green", hover_color="darkgreen", command=self.adicionar_produto)
        self.btn_adicionar.pack(side="left", padx=10)

        self.btn_editar = ctk.CTkButton(botoes_frame, text="Editar", fg_color="orange", hover_color="darkorange", command=self.editar_produto)
        self.btn_editar.pack(side="left", padx=10)

        self.btn_excluir = ctk.CTkButton(botoes_frame, text="Excluir", fg_color="red", hover_color="darkred", command=self.excluir_produto)
        self.btn_excluir.pack(side="left", padx=10)

        self.btn_limpar = ctk.CTkButton(botoes_frame, text="Limpar Campos", command=self.limpar_campos)
        self.btn_limpar.pack(side="left", padx=10)

        #lista dos produtos cadastrados (scroll)
        ctk.CTkLabel(self, text="Produtos Cadastrados (Clique em um produto para selecionar):", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=20, pady=(15, 5))
        
        self.scroll_produtos = ctk.CTkScrollableFrame(self, width=650, height=230)
        self.scroll_produtos.pack(padx=20, pady=5)

        self.atualizar_lista_visual()

    def validar_entradas(self):
        nome = self.entry_nome.get().strip()
        categoria = self.entry_categoria.get().strip()
        preco_str = self.entry_preco.get().strip()
        qtd_str = self.entry_quantidade.get().strip()

        if not nome or not categoria or not preco_str or not qtd_str:
            messagebox.showerror("Erro", "Todos os campos devem ser preenchidos!")
            return None

        try:
            preco = float(preco_str.replace(",", "."))
            quantidade = int(qtd_str)
            if preco < 0 or quantidade < 0:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Erro", "Preço e quantidade devem ser valores numéricos válidos!")
            return None

        return nome, categoria, preco, quantidade

    def adicionar_produto(self):
        dados = self.validar_entradas()
        if not dados:
            return
        
        nome, categoria, preco, quantidade = dados
        novo_produto = Produto(self.proximo_id, nome, categoria, preco, quantidade)
        self.produtos.append(novo_produto)
        self.proximo_id += 1

        messagebox.showinfo("Sucesso", f"Produto '{nome}' cadastrado com sucesso!")
        self.limpar_campos()
        self.atualizar_lista_visual()

    def editar_produto(self):
        if self.produto_selecionado_index is None:
            messagebox.showwarning("Aviso", "Selecione um produto na lista para editar.")
            return

        dados = self.validar_entradas()
        if not dados:
            return

        nome, categoria, preco, quantidade = dados
        produto = self.produtos[self.produto_selecionado_index]
        
        produto.set_nome(nome)
        produto.set_categoria(categoria)
        produto.set_preco(preco)
        produto.set_quantidade(quantidade)

        messagebox.showinfo("Sucesso", "Produto atualizado com sucesso!")
        self.limpar_campos()
        self.atualizar_lista_visual()

    def excluir_produto(self):
        if self.produto_selecionado_index is None:
            messagebox.showwarning("Aviso", "Selecione um produto na lista para excluir.")
            return

        produto = self.produtos.pop(self.produto_selecionado_index)
        messagebox.showinfo("Sucesso", f"Produto '{produto.get_nome()}' excluído com sucesso!")
        self.limpar_campos()
        self.atualizar_lista_visual()

    def selecionar_produto(self, index):
        self.produto_selecionado_index = index
        produto = self.produtos[index]

        self.entry_nome.delete(0, "end")
        self.entry_nome.insert(0, produto.get_nome())

        self.entry_categoria.delete(0, "end")
        self.entry_categoria.insert(0, produto.get_categoria())

        self.entry_preco.delete(0, "end")
        self.entry_preco.insert(0, str(produto.get_preco()))

        self.entry_quantidade.delete(0, "end")
        self.entry_quantidade.insert(0, str(produto.get_quantidade()))

    def limpar_campos(self):
        self.entry_nome.delete(0, "end")
        self.entry_categoria.delete(0, "end")
        self.entry_preco.delete(0, "end")
        self.entry_quantidade.delete(0, "end")
        self.produto_selecionado_index = None

    def atualizar_lista_visual(self):
        for widget in self.scroll_produtos.winfo_children():
            widget.destroy()

        if not self.produtos:
            lbl_vazio = ctk.CTkLabel(self.scroll_produtos, text="Nenhum produto cadastrado.")
            lbl_vazio.pack(pady=10)
            return

        for index, produto in enumerate(self.produtos):
            texto = f"Nome: {produto.get_nome()} | Categoria: {produto.get_categoria()} | Preço: R$ {produto.get_preco():.2f} | Estoque: {produto.get_quantidade()}"
            btn = ctk.CTkButton(
                self.scroll_produtos, 
                text=texto, 
                anchor="w", 
                fg_color="gray25", 
                hover_color="gray35",
                command=lambda idx=index: self.selecionar_produto(idx)
            )
            btn.pack(fill="x", pady=4, padx=5)

if __name__ == "__main__":
    app = AgilApp()
    app.mainloop()