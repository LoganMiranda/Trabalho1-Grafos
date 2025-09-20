from enum import Enum

class Status(Enum):
    DEFENDIDO = "Defendido"
    QUEIMADO = "Queimado"
    INTOCADO = "Intocado"

def criar_grafo(grafo, arestas):

    for u, v in arestas:
        # Adiciona u -> v
        if u not in grafo:
            grafo[u] = {"vizinhos": [], "classificacao": Status.INTOCADO}
        grafo[u]["vizinhos"].append(v)

        # Adiciona v -> u (pois é não-direcionado)
        if v not in grafo:
            grafo[v] = {"vizinhos": [], "classificacao": Status.INTOCADO}
        grafo[v]["vizinhos"].append(u)

    return grafo


# Exemplo de uso:
# arestas = [(1, 2), (1, 3), (2, 4), (3, 5), (4, 5)]
# grafo = criar_grafo(arestas)
def tem_vertice_intocado(grafo):
    return any(vertice["classificacao"] == Status.INTOCADO for vertice in grafo.values())

def fogo_pode_expandir(vertices_fogo):
    return any(
        grafo[vizinho]["classificacao"] == Status.INTOCADO
        for vertice in vertices_fogo
        for vizinho in grafo[vertice]["vizinhos"]
    )

def queima_vertices_vizinhos(vertices_fogo):
    # print(vertices_fogo)
    novos_vertices_queimados = set()
    for vertice_fogo in vertices_fogo:
        for vizinho in grafo[vertice_fogo]["vizinhos"]:
            if grafo[vizinho]["classificacao"] != Status.DEFENDIDO:
                grafo[vizinho]["classificacao"] = Status.QUEIMADO
                if vizinho not in vertices_fogo:
                    novos_vertices_queimados.add(vizinho)
                print(f"vertice {vizinho} QUEIMADO")
    return novos_vertices_queimados

def calcula_grau_vertices_vizinhos(vertices_fogo):
    graus_vertices = {}
    for vertice in vertices_fogo:
        for vizinho in grafo[vertice]["vizinhos"]:
            if grafo[vizinho]["classificacao"] != Status.DEFENDIDO:
                graus_vertices[vizinho] = len(grafo[vizinho]["vizinhos"])
    return sorted(graus_vertices.items(), key=lambda x: x[1], reverse=True)


def coloca_bombeiro(vertices_fogo, qtd_bombeiros):
    graus_vertices = calcula_grau_vertices_vizinhos(vertices_fogo)
    for i in range(min(qtd_bombeiros, len(graus_vertices))):
        vertice_escolhido = graus_vertices[i][0]
        grafo[vertice_escolhido]["classificacao"] = Status.DEFENDIDO     



arquivo = str(input("Qual é o arquivo contendo o grafo?"))
# qtd_bombeiros = int(input("Qual é a quantidade de bombeiros disponiveis?"))
for qtd_bombeiros in range(1, 11):
    print(f"PROCESSANDO COM {qtd_bombeiros} BOMBEIROS")
    grafo = {}
    with open(arquivo, "r", encoding="utf-8") as file:
        linhas = file.readlines()
        vertice_fogo = int(linhas[2].strip())
        for linha in linhas:
            dados = linha.strip().split()
            if len(dados) == 2: #se tiver 2 numeros na mesma linha, então é aresta
                u, v = dados
                grafo = criar_grafo(grafo, [(int(u), int(v))])


    vertices_fogo = [vertice_fogo]
    tempo = 0
    print(f"Instante de tempo t={tempo}")
    grafo[vertice_fogo]["classificacao"] = Status.QUEIMADO
    while tem_vertice_intocado(grafo) and fogo_pode_expandir(vertices_fogo):
        tempo += 1
        print(f"Instante de tempo t={tempo}")
        coloca_bombeiro(vertices_fogo, qtd_bombeiros)
        vertices_defendidos = len([vertice for vertice in grafo if grafo[vertice]["classificacao"] == Status.DEFENDIDO ])
        print(f"Vertices Defendidos = {vertices_defendidos}")

        tempo += 1
        print(f"Instante de tempo t={tempo}")
        vertices_fogo = queima_vertices_vizinhos(vertices_fogo)
        vertices_queimados = len([vertice for vertice in grafo if grafo[vertice]["classificacao"] == Status.QUEIMADO ])
        print(f"Vertices Queimados = {vertices_queimados}")

    print("FIM")
    print(f"O programa levou {tempo} t Tempos para ser concluido. (Partindo de t=0)")
    vertices_salvos = [vertice for vertice in grafo if grafo[vertice]["classificacao"] == Status.DEFENDIDO or grafo[vertice]["classificacao"] == Status.INTOCADO ]
    vertices_salvos.sort(reverse=False)
    print(f"Quantidade de Vertices Defendidos ou Intocados = {len(vertices_salvos)}")
    print(f"Vertices Defendidos ou Intocados = {vertices_salvos}")

    vertices_queimados = len([vertice for vertice in grafo if grafo[vertice]["classificacao"] == Status.QUEIMADO ])
    print(f"Vertices Queimados = {vertices_queimados}")



