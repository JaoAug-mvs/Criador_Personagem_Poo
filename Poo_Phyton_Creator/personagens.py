# Arquivo: personagens.py

class Personagem:
    def __init__(self, nome, nivel, vida):
        self.nome = nome
        self.nivel = nivel
        self._vida = vida  # Atributo privado (Encapsulamento)

    # Métodos Get e Set para acessar a vida com segurança
    def get_vida(self):
        return self._vida

    def set_vida(self, valor):
        if valor < 0:
            self._vida = 0
        else:
            self._vida = valor

    # Métodos de ação genéricos
    def mostrar_status(self):
        print(f"Nome: {self.nome} | Nível: {self.nivel} | Vida: {self._vida}")

    def atacar(self):
        print(f"{self.nome} realizou um ataque básico!")

    def sofrer_dano(self, valor):
        self.set_vida(self.get_vida() - valor)
        print(f"[{self.nome}] sofreu {valor} de dano! Vida restante: {self.get_vida()}")

    def recuperar_vida(self, valor):
        self.set_vida(self.get_vida() + valor)
        print(f"[{self.nome}] recuperou {valor} de vida! Vida atual: {self.get_vida()}")


# Subclasses (Herança e Polimorfismo)

class Guerreiro(Personagem):
    def __init__(self, nome, nivel, vida, forca):
        super().__init__(nome, nivel, vida)
        self.forca = forca

    def atacar(self):
        print(f"{self.nome}: Atacou com espada!")


class Mago(Personagem):
    def __init__(self, nome, nivel, vida, mana):
        super().__init__(nome, nivel, vida)
        self.mana = mana

    def atacar(self):
        print(f"{self.nome}: Lançou bola de fogo!")


class Arqueiro(Personagem):
    def __init__(self, nome, nivel, vida, precisao):
        super().__init__(nome, nivel, vida)
        self.precisao = precisao

    def atacar(self):
        print(f"{self.nome}: Atirou uma flecha!")