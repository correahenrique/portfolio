class Notificacao:
    def enviar(self):
        return "Enviando notificação..."


class NotificacaoEmail(Notificacao):
    def enviar(self):
        return "Notificação enviada por e-mail."


class NotificacaoSMS(Notificacao):
    def enviar(self):
        return "Notificação enviada por SMS."


for notificacao in (NotificacaoEmail(), NotificacaoSMS()):
    print(notificacao.enviar())
