class Email:
    def __init__(self, remetente, destinatario, assunto):
        self.remetente = remetente
        self.destinatario = destinatario
        self.assunto = assunto

    def enviar(self):
        return f"E-mail enviado de {self.remetente} para {self.destinatario} | Assunto: {self.assunto}"
