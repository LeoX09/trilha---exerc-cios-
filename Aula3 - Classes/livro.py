class Livro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.paginas_lidas = None

    def ler(self, quantidade):
        return self.paginas_lidas + quantidade

    def set_paginas(self, paginas):
       self.paginas = paginas

    def set_paginas_lidas(self, paginas_lidas):
        self.paginas_lidas = paginas_lidas

    def get_paginas(self):
        return self.paginas

    def get_paginas_lidas(self):
        return self.paginas_lidas
    
    def progresso(self):
        print(f"Porcentagem: {(self.paginas_lidas/self.paginas) * 100}%")

livro = Livro("A", "BB", 3000)
livro.ler(300)
livro.progresso()


        