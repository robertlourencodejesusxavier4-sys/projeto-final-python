import random

class Personagem:
    def __init__(self, nome, vida, ataque):
        self.nome = nome
        self.vida = vida
        self.vida_max = vida
        self.ataque = ataque
        self.nivel = 1
        self.exp = 0
        self.pocoes = 3

    def atacar(self, inimigo):
        dano = random.randint(self.ataque - 3, self.ataque + 3)
        dano = max(1, dano)
        inimigo.vida -= dano
        print(f"{self.nome} causou {dano} de dano!")

    def curar(self):
        if self.pocoes > 0:
            cura = random.randint(20, 35)
            self.vida = min(self.vida + cura, self.vida_max)
            self.pocoes -= 1
            print(f"Você recuperou {cura} de vida!")
        else:
            print("Você não possui poções!")

    def ganhar_exp(self, quantidade):
        self.exp += quantidade

        if self.exp >= self.nivel * 20:
            self.exp = 0
            self.nivel += 1
            self.vida_max += 10
            self.vida = self.vida_max
            self.ataque += 2

            print("\n*** VOCÊ SUBIU DE NÍVEL! ***")
            print(f"Nível: {self.nivel}")
            print(f"Vida máxima: {self.vida_max}")
            print(f"Ataque: {self.ataque}")


class Monstro:
    def __init__(self, nome, vida, ataque):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque

    def atacar(self, jogador):
        dano = random.randint(self.ataque - 2, self.ataque + 2)
        dano = max(1, dano)
        jogador.vida -= dano
        print(f"{self.nome} causou {dano} de dano!")


nomes_monstros = [
    ("Goblin", 30, 6),
    ("Esqueleto", 40, 8),
    ("Orc", 55, 10),
    ("Lobo Sombrio", 45, 9),
    ("Troll", 70, 12)
]

print("=" * 40)
print("          RPG DE AVENTURA")
print("=" * 40)

nome = input("Digite o nome do herói: ")

jogador = Personagem(nome, 100, 12)

while jogador.vida > 0:

    nome_monstro, vida, atk = random.choice(nomes_monstros)
    inimigo = Monstro(nome_monstro, vida, atk)

    print("\n" + "=" * 40)
    print(f"Um {inimigo.nome} apareceu!")
    print("=" * 40)

    while inimigo.vida > 0 and jogador.vida > 0:

        print(f"\n{jogador.nome}")
        print(f"Vida: {jogador.vida}/{jogador.vida_max}")
        print(f"Poções: {jogador.pocoes}")
        print(f"Nível: {jogador.nivel}")
        print(f"EXP: {jogador.exp}/{jogador.nivel * 20}")

        print(f"\n{inimigo.nome}")
        print(f"Vida: {inimigo.vida}")

        print("\n1 - Atacar")
        print("2 - Usar poção")
        print("3 - Fugir")

        escolha = input("> ")

        if escolha == "1":
            jogador.atacar(inimigo)

            if inimigo.vida > 0:
                inimigo.atacar(jogador)

        elif escolha == "2":
            jogador.curar()

            if inimigo.vida > 0:
                inimigo.atacar(jogador)

        elif escolha == "3":
            print("Você fugiu!")
            break

        else:
            print("Opção inválida!")

    if jogador.vida <= 0:
        break

    if inimigo.vida <= 0:
        print(f"\nVocê derrotou o {inimigo.nome}!")

        exp = random.randint(10, 18)
        print(f"Ganhou {exp} de experiência!")

        jogador.ganhar_exp(exp)

        if random.randint(1, 100) <= 30:
            jogador.pocoes += 1
            print("O inimigo deixou uma poção!")

print("\n=========================")
print("GAME OVER")
print(f"Você chegou ao nível {jogador.nivel}.")
print("=========================")