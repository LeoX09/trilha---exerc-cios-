from abc import ABC, abstractmethod
from pick import pick
import random

LIMITE_DANO_TOTAL = 7       # 1 - 7: Dano cheio
LIMITE_RESISTENCIA = 17     # 8 - 17: Defende parte do dano
REDUCAO_RESISTENCIA = 0.50  # Divide o dano pela metade
MULTIPLICADOR_REFLEXAO = 2  # Devolve o dano 2x mais forte
BONUS_CRITICO = 1.30        # Bônus de 30% ao dano crítico
LIMITE_CRITIO = 18          # Crítico do Arqueiro
RECARGA_ARQUEIRO = 3        # Turnos até o arqueiro pode usar essa habilidade de novo

class Personagem(ABC):
    def __init__(self, nome, vida_maxima):
        if not nome.strip():
            raise ValueError("Por favor, adicone algum nome!")
        self.nome = nome
        self.vida_maxima = vida_maxima
        self.vida_atual = vida_maxima

    @property
    def vida(self):
        return self.vida_atual

    @property
    def vivo(self):
        return self.vida_atual > 0

    def ajustar_dano(self, dano):
        return dano
    
    def perder_vida(self, dano):
        self.vida_atual = max(0, self.vida_atual - dano)

    def ao_receber_dano (self, dano_bruto, atacante):
        pass

    # Função que vai ajustar dano
    def receber_dano(self, dano, atacante=None):
        dado = rolar_d20()

        if dado > LIMITE_RESISTENCIA:
            print(f"{self.nome} tirou {dado} e ESQUIVOU!")
            return

        dano_bruto = dano
        if dado > LIMITE_DANO_TOTAL:
            dano = int(dano * (1 - REDUCAO_RESISTENCIA))
            print(f"{self.nome} tirou {dado} e resistiu: {dano} de DANO!")
        else:
            print(f"{self.nome} tirou {dado} e levou o golpe total: {dano}")

        self.perder_vida(dano)
        self.ao_receber_dano(dano_bruto, atacante)
    
    def passar_turno(self):
        pass
    
    def __str__(self):
        return f"{self.nome} ({type(self).__name__}) - vida: {self.vida_atual}/{self.vida_maxima}"

    @abstractmethod
    def atacar(self, alvo):
        ...

    @abstractmethod
    def habilidade_especial(self, alvo):
        ...

# Personagens

# A classe Guerreiro
class Guerreiro(Personagem):
    def __init__(self, nome):
        super().__init__(nome, vida_maxima=200)
        self.dano = 20
        self.reflexao = True

    def atacar(self, alvo):
        print(f"{self.nome} ataca {alvo.nome}")
        alvo.receber_dano(self.dano, self)

    def habilidade_especial(self, alvo):
        self.reflexao = True
        print(f"{self.nome} assume postura de reflexão: O proximo ataque reflete 100% do dano")
        return True

    def ao_receber_dano(self, dano_bruto, atacante):
        if self.reflexao and atacante is not None:
            self.reflexao = False
            devolvido = dano_bruto * MULTIPLICADOR_REFLEXAO
            print(f"{self.nome} reflete {devolvido} de dano em {atacante.nome}!")
            atacante.perder_vida(devolvido)

# Classe do Mago
class Mago(Personagem):
    def __init__(self, nome):
        super().__init__(nome, vida_maxima=120)
        self.mana = 100
        self.dano = 35

    def atacar(self, alvo):
        print(f"{self.nome} ataca {alvo.nome}")
        alvo.receber_dano(self.dano, self)

    # Ataque especial, o dano é dobrado
    def habilidade_especial(self, alvo):
        if self.mana < 60:
            print(f"{self.mana}, mana insuficiente!")
            return False
        
        self.mana -= 60
        print(f"{self.nome} lança o seu feitiço mais poderoso em {alvo.nome}")
        alvo.receber_dano(self.dano * 2, self)
        return True

    def __str__(self):
         return super().__str__() + f" - mana: {self.mana}"

# Classe do Arqueiro
class Arqueiro(Personagem):
    def __init__(self, nome):
        super().__init__(nome, vida_maxima=160)
        self.dano_base = 27
        self.recarga = 0

    def atacar(self, alvo):
        dado = rolar_d20()
        dano = self.dano_base
        if self.critico(dado): # Se o crítico for ativado recebe 30% a mais de dano
            dano = int(self.dano_base * BONUS_CRITICO)
            print(f"{self.nome} o ARQUEIRO acertou dano CRÍTICO ({dado}) em {alvo.nome}!")
        else:
            print(f"{self.nome} atira em {alvo.nome}!")

        alvo.receber_dano(dano, self)

    # Aplicar dano crítico ao alvo
    def critico(self, dado):
        return dado >= LIMITE_CRITIO

    # Habilidade vai atacar duas vezes caso o alvo ainda esteja vivo
    def habilidade_especial(self, alvo):
        if self.recarga > 0:
            print(f"{self.nome} ainda precisa de {self.recarga} turno(s) para utilizar a habilidade!")
            return False
        self.recarga = RECARGA_ARQUEIRO
        print(f"{self.nome} dispara duas flexas!")
        self.atacar(alvo)
        if alvo.vivo and self.vivo:
            self.atacar(alvo)
        return True

    def passar_turno(self):
        if self.recarga > 0:
            self.recarga -= 1

    def __str__(self):
        return super().__str__() + f" - recarga: {self.recarga}"

# Função rolar dados
def rolar_d20():
    return random.randint(1, 20)

CLASSES = {
    "Guerreiro": Guerreiro,
    "Arqueiro": Arqueiro,
    "Mago": Mago
}

NOMES_INIMIGOS = ["Varkon", "Nexar", "Marvath", "Zerath", "Kaelgor"]

def criar_personagem(nome_classe, nome):
    return CLASSES[nome_classe](nome)

def escolher_acao_jogador(heroi, inimigo):
    while True:
        print("\nEscolha sua ação:")
        print("1. Atacar Inimigo")
        print("2. Habilidade Especial")
        escolha = int(input("> ").strip())
        if escolha == 1:
            heroi.atacar(inimigo)
            return
        if escolha == 2:
            if heroi.habilidade_especial(inimigo):
                return
            continue
        print("Opção inválida.")

def escolha_acao_inimigo(inimigo, heroi):
    if random.random() < 0.30 and inimigo.habilidade_especial(heroi):
        return
    inimigo.atacar(heroi)

def batalha(heroi, inimigo):
    rodada = 1
    while heroi.vivo and inimigo.vivo:
        print(f"\n-----Rodada {rodada}-----")
        print(heroi)
        print(inimigo)

        heroi.passar_turno()
        escolher_acao_jogador(heroi, inimigo)
        if not (heroi.vivo and inimigo.vivo):
            break

        inimigo.passar_turno()
        print()
        escolha_acao_inimigo(inimigo, heroi)
        rodada += 1

    print("\nFIM DA BATALHA")
    if heroi.vivo:
        print(f"{heroi.nome} venceu!")
    else:
        print(f"{inimigo.nome} venceu. Você foi derrotado.")

def main():
    nome = ""
    while not nome.strip():
        nome = input("Digite o nome do heroi:\t")

    opcao, _indice = pick(list(CLASSES), "Selecione sua classe:")
    heroi = criar_personagem(opcao, nome)

    classe_inimiga = random.choice(list(CLASSES))
    inimigo = criar_personagem(classe_inimiga, random.choice(NOMES_INIMIGOS))

    print(f"\n{heroi}")
    print(f"vs\n{inimigo}")
    batalha(heroi, inimigo)

if __name__ == "__main__":
    main()