# Declaração de Classe
class Gafanhoto:
    def __init__(self): #metodo
        # atributo de instancia
        self.nome = ""
        self.idade = 0

    # Métodos de Instância
    def aniversario(self):
        self.idade = self.idade + 1

    def mensagem(self):
        return f"{self.nome} é Gafanhoto e tem {self.idade} anos"
#Declaração de Objetos
g1 = Gafanhoto()
g1.nome = "Maria"
g1.idade = 17
g1.aniversario()
print(g1.mensagem())
g2 = Gafanhoto()
g2.nome = "Mauro"
g2.idade = 50

print(g2.mensagem())