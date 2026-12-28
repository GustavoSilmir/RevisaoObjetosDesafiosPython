# Declaração de Classe
class Gafanhoto:
    """
     Essa classe cria um gafanhoto
    """
    def __init__(self, nome = "", idade = 0): #metodo
        # atributo de instancia
        self.nome = nome
        self.idade = idade

    # Métodos de Instância
    def aniversario(self):
        self.idade = self.idade + 1

    def mensagem(self):
        return f"{self.nome} é Gafanhoto e tem {self.idade} anos"
    def __str__(self):
        return "vou te mostrar uma coisa..."
    def __getstate(self):
        return f"Estado: nome = {nome} idade ={idade}"
#Declaração de Objetos
g1 = Gafanhoto(nome="Maria",idade=17)
g1.aniversario()
print(g1.mensagem())
g2 = Gafanhoto(nome="Mauro", idade=17)



print(g1)
print(g1.__dict__)
print(g1.__getstate__())
print(g1.__class__)