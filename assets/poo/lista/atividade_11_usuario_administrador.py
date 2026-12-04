class Usuario:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email


class Administrador(Usuario):
    def __init__(self, nome, email, nivel_acesso):
        super().__init__(nome, email)
        self.nivel_acesso = nivel_acesso

    def exibir_permissoes(self):
        print(f"{self.nome} tem acesso nível {self.nivel_acesso}: pode criar, editar e excluir usuários.")


admin = Administrador("Henrique", "henrique@email.com", 5)
print(f"{admin.nome} - {admin.email}")
admin.exibir_permissoes()
