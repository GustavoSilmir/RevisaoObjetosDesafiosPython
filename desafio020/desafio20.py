from rich import print
from rich.panel import Panel
from rich import inspect

class Gamer:
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.favoritos = list()

    def add_favoritos(self, game):
        self.favoritos.append(game)
        self.favoritos = sorted(self.favoritos, key=str.lower)

    def ficha(self):
        conteudo = f"Nome real: {self.nome}"
        conteudo += f"\nJogos Favoritos:\n"
        for num, game in enumerate(self.favoritos):
            conteudo += f":video_game: [yellow]{game}\n[/]"
        painel = Panel(conteudo, title=f"Jogador {self.nick}")
        print(painel)

j1 = Gamer("Fabricio da Silva", "detonador2025")
j1.add_favoritos("Marios World")
j1.add_favoritos("Marios Bross")

j1.ficha()