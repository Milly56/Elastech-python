nomes = ["Maria", "Ana", "Julia", "Beatriz", "Laura"]

print("Questão 1")
print("Lista completa:", nomes)
print("Primeiro nome:", nomes[0])
print("Último nome:", nomes[-1])


# Questão 2
print("\nQuestão 2")

nomes.append("Camila")
print("Depois do append:", nomes)

nomes.insert(0, "Sofia")
print("Depois do insert:", nomes)

nomes.pop()
print("Depois do pop:", nomes)


print("\nQuestão 3")

numeros = [3, 7, 10, 4, 15, 22, 9]

print("Soma:", sum(numeros))
print("Maior:", max(numeros))
print("Menor:", min(numeros))
print("Lista ordenada:", sorted(numeros))


print("\nQuestão 4")

notas = {
    "Maria": 8.5,
    "Ana": 9.0,
    "Julia": 7.5
}

print("Dicionário completo:", notas)
print("Nota da Ana:", notas["Ana"])


print("\nQuestão 5")

try:
    print(notas["Beatriz"])
except KeyError as erro:
    print("Erro:", erro)

print("Nota da Beatriz:", notas.get("Beatriz", 0))

notas["Beatriz"] = 8.0
print("Depois de adicionar Beatriz:", notas)

notas["Maria"] = 10.0
print("Depois de alterar a nota de Maria:", notas)


print("\nQuestão 6")

print("Chaves:", notas.keys())
print("Valores:", notas.values())
print("Itens:", notas.items())

lista_chaves = list(notas.keys())
print("Chaves convertidas em lista:", lista_chaves)


print("\nQuestão 7")

lista1 = ["Maria", "Ana", "Julia", "Maria", "Ana"]
lista2 = ["Ana", "Beatriz", "Laura", "Ana", "Laura"]

set1 = set(lista1)
set2 = set(lista2)

print("Set 1:", set1)
print("Elementos únicos do set 1:", len(set1))

print("Set 2:", set2)
print("Elementos únicos do set 2:", len(set2))


print("\nQuestão 8")

print("Interseção:", set1 & set2)
print("União:", set1 | set2)
print("Diferença:", set1 - set2)


print("\nQuestão 9")

nomes_repetidos = ["Ana", "Maria", "Ana", "Julia", "Maria"]

nomes_unicos = list(set(nomes_repetidos))

print("Lista original:", nomes_repetidos)
print("Lista sem duplicatas:", nomes_unicos)

try:
    print(set1[0])
except TypeError as erro:
    print("Erro:", erro)


print("\nQuestão 10")

frase = "Python é uma linguagem de programação"

print("Maiúsculas:", frase.upper())
print("Minúsculas:", frase.lower())


print("\nQuestão 11")

texto = "       python é legal         "

print("Tamanho antes:", len(texto))

texto_limpo = texto.strip()

print("Texto sem espaços:", texto_limpo)
print("Tamanho depois:", len(texto_limpo))

texto_substituido = texto_limpo.replace("python", "Java")

print("Depois do replace:", texto_substituido)


print("\nQuestão 12")

dados = "nome;idade;cidade"

partes = dados.split(";")

print("Lista:", partes)
print("Segunda parte:", partes[1])

palavras = ["Python", "é", "legal"]

frase_junta = " ".join(palavras)

print("Frase:", frase_junta)


print("\nQuestão 13")

def somar(a, b):
    return a + b

resultado = somar(5, 3)

print("Resultado da soma:", resultado)

print("\nQuestão 14")

def saudacao(nome):
    return f"Olá, {nome}!"

print(saudacao("Maria"))
print(saudacao("Ana"))
print(saudacao("Julia"))


# Questão 15
print("\nQuestão 15")

class AlunaApresentacao:

    def __init__(self, nome):
        self.nome = nome

    def apresentar(self):
        print(f"Meu nome é {self.nome}")


aluna1 = AlunaApresentacao("Maria")

aluna1.apresentar()


print("\nQuestões 16, 17 e 18")

class Aluna:

    def __init__(self, nome, idade, notas=None):
        self.nome = nome
        self.idade = idade
        self.notas = notas if notas is not None else []

    def media(self):
        if len(self.notas) == 0:
            return 0

        return sum(self.notas) / len(self.notas)

    def __str__(self):
        return f"Aluna: {self.nome} ({self.idade} anos)"

aluna1 = Aluna("Maria", 18, [8.0, 10.0])
aluna2 = Aluna("Ana", 20, [7.0, 9.0])

print("\nQuestão 16")
print("Nome:", aluna1.nome)
print("Idade:", aluna1.idade)

print("Nome:", aluna2.nome)
print("Idade:", aluna2.idade)


print("\nQuestão 17")
print("Média da Maria:", aluna1.media())
print("Média da Ana:", aluna2.media())

aluna3 = Aluna("Julia", 19)

print("Média da Julia:", aluna3.media())


print("\nQuestão 18")
print(aluna1)

lista_alunas = [aluna1, aluna2]

print(lista_alunas)
