from atividade_05_livro_biblioteca import LivroBiblioteca

livro = LivroBiblioteca("Python Fluente", "Luciano Ramalho")

livro.emprestar()  # primeira vez: deve funcionar
livro.emprestar()  # segunda vez: deve avisar que já está emprestado
print(f"Disponível: {livro.disponivel}")
