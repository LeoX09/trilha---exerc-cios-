class Funcionario:
    def __init__(self, nome, salario_base):
        self.nome = nome
        self.salario_base = salario_base

    def calcular_salario(self):
        return self.salario_base

class Gerente(Funcionario):
    def __init__(self, nome, salario_base, bonus):
        super().__init__(nome, salario_base)
        self.bonus = bonus

    def retornar_salario(self):
        return self.salario_base + self.bonus

class Vendedor(Funcionario):
    def __init__(self, nome, salario_base, vendas, comissao):
        super().__init__(nome, salario_base)
        self.comissao = comissao
        self.vendas = vendas

    def retornar_salario(self):
        return self.salario_base + self.vendas * self.comissao / 100

gerente = Gerente("Julio", 3000, 1000)
vendedor = Vendedor("Marcos", 2000, 10, 1000)

print(gerente.retornar_salario())
print(vendedor.retornar_salario())

        
        