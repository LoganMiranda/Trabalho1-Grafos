from enum import Enum

class Status(Enum):
    DEFENDIDO = "Defendido"
    QUEIMADO = "Queimado"
    INTOCADO = "Intocado"


class Vertice:
    def __init__(self, id):
        self.id = id
        self.vizinhos = []
        self.classificacao = Status.INTOCADO

    def grau(self):
        return len(self.vizinhos)


class Grafo:
    def __init__(self):
        self.vertices = {}

    def adicionar_aresta(self, u, v):
        if u not in self.vertices:
            self.vertices[u] = Vertice(u)
        if v not in self.vertices:
            self.vertices[v] = Vertice(v)

        self.vertices[u].vizinhos.append(v)
        self.vertices[v].vizinhos.append(u)

    def tem_vertice_intocado(self):
        return any(v.classificacao == Status.INTOCADO for v in self.vertices.values())

    def fogo_pode_expandir(self, vertices_fogo):
        return any(
            self.vertices[vizinho].classificacao == Status.INTOCADO
            for vertice in vertices_fogo
            for vizinho in self.vertices[vertice].vizinhos
        )

    def queima_vertices_vizinhos(self, vertices_fogo):
        novos_vertices_queimados = set()
        for vertice_fogo in vertices_fogo:
            for vizinho in self.vertices[vertice_fogo].vizinhos:
                if self.vertices[vizinho].classificacao != Status.DEFENDIDO:
                    self.vertices[vizinho].classificacao = Status.QUEIMADO
                    if vizinho not in vertices_fogo:
                        novos_vertices_queimados.add(vizinho)
                    # print(f"Vértice {vizinho} QUEIMADO")
        return novos_vertices_queimados

    def calcula_grau_vertices_vizinhos(self, vertices_fogo):
        graus_vertices = {}
        for vertice in vertices_fogo:
            for vizinho in self.vertices[vertice].vizinhos:
                if self.vertices[vizinho].classificacao != Status.DEFENDIDO:
                    graus_vertices[vizinho] = self.vertices[vizinho].grau()
        return sorted(graus_vertices.items(), key=lambda x: x[1], reverse=True)

    def coloca_bombeiro(self, vertices_fogo, qtd_bombeiros):
        graus_vertices = self.calcula_grau_vertices_vizinhos(vertices_fogo)
        for i in range(min(qtd_bombeiros, len(graus_vertices))):
            vertice_escolhido = graus_vertices[i][0]
            self.vertices[vertice_escolhido].classificacao = Status.DEFENDIDO
            print(f"\t Bombeiro DEFENDEU o vértice {vertice_escolhido}")
        print()


arquivo = str(input("Qual é o arquivo contendo o grafo? "))
qtd_bombeiros = int(input("Qual é a quantidade de bombeiros disponíveis?"))
print()

grafo = Grafo()
with open(arquivo, "r", encoding="utf-8") as arq:
    linhas = arq.readlines()
    vertice_fogo = int(linhas[2].strip())
    for linha in linhas:
        dados = linha.strip().split()
        if len(dados) == 2:
            u, v = map(int, dados)
            grafo.adicionar_aresta(u, v)

vertices_fogo = [vertice_fogo]
tempo = 0
print(f"Instante de tempo t={tempo}. Zero bombeiros, pois fogo começa agora.")
grafo.vertices[vertice_fogo].classificacao = Status.QUEIMADO

while grafo.tem_vertice_intocado() and grafo.fogo_pode_expandir(vertices_fogo):
    tempo += 1
    print(f"Instante de tempo t={tempo}")
    grafo.coloca_bombeiro(vertices_fogo, qtd_bombeiros)
    vertices_defendidos = len([v for v in grafo.vertices.values() if v.classificacao == Status.DEFENDIDO])
    # print(f"Vértices Defendidos = {vertices_defendidos}")

    tempo += 1
    print(f"Instante de tempo t={tempo}. Fogo espalha para os vizinhos.")
    vertices_fogo = grafo.queima_vertices_vizinhos(vertices_fogo)
    vertices_queimados = len([v for v in grafo.vertices.values() if v.classificacao == Status.QUEIMADO])
    # print(f"Vértices Queimados = {vertices_queimados}")

print()
print("FIM")
print(f"O programa levou {tempo}t Tempos para ser concluído. (Partindo de t=0)")

vertices_salvos = [v.id for v in grafo.vertices.values() if v.classificacao in (Status.DEFENDIDO, Status.INTOCADO)]
vertices_salvos.sort()
print(f"Quantidade de Vértices Defendidos ou Intocados = {len(vertices_salvos)}")
print(f"Vértices Defendidos ou Intocados = {vertices_salvos}")

vertices_queimados = len([v for v in grafo.vertices.values() if v.classificacao == Status.QUEIMADO])
print(f"Vértices Queimados = {vertices_queimados}")
