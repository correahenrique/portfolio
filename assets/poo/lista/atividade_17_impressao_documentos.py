class DocumentoPDF:
    def imprimir(self):
        return "Imprimindo documento PDF..."


class DocumentoWord:
    def imprimir(self):
        return "Imprimindo documento Word..."


def imprimir_documento(documento):
    print(documento.imprimir())


imprimir_documento(DocumentoPDF())
imprimir_documento(DocumentoWord())
