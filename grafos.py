'''python

#lista de principal é criar uma lista para cada vertice onde serão resprensentados quem são os vizinhos de cada vertice
#o indice da lista representa o vertice


#criando um dicionario


def criar_grafo(num_vertices){
    lista_adj = [[] for i in range(n)]
    grafo = {
        "num_vertices" = num_vertices,
        "lista_adj":lista_adj
    }


    return grafo
}


#adicionar uma aresta: colocar os vertices dentro do outro como forma de rerpresentar que estão ligados


def adicionar_aresta(grafo,v1,v2){
    #verificacao se os verticies esta dentro da lista de adjacencia
    if v1 >= grafo["num_vertices"] or v2 >= grafo["num_vertices"]:
        print("Vértice não existe")
        return


    if v2 not in grafo["lista_adj"][v1]:
        grafo["lista_adj"][v1].append(v2)


     if v1 not in grafo["lista_adj"][v2]:
        grafo["lista_adj"][v2].append(v1)
}


#remover aresta: reitrar a o vertice dalista de vizinhos de outro vertice


def removeraresta (grafo, v1, v2){
    if v1 >= grafo["num_vertices"] or v2 >= grafo["num_vertices"]:
 print("Vértice não existe")
        return
    try:
        grafo["lista_adj"][v1].remove(v2)
        grafo["lista_adj"][v2].remove(v1)
    except ValueError:
        print("Aresta não existe")


}


def imprimir_grafo(grafo){
    for i in range(grafo["num_vertices"]):
        print(f"Vertice{i}: {grafo['lista_adj'][i]}")
}


#verificar se dois vertices sao adjacentes


def vizinhos (grafo,v1,v2){
    if v1 < 0 or v1 >= grafo["num_vertices"] or v2 < 0 or v2 >= grafo["num_vertices"]:
        print("Vértice não existe")
        return False
    return v2 in grafo["lista_adj"][v1]
    #retornar se é verdadeiro ou falso
}


def graudovertice (grafo, v){
    if v < 0 or v >= grafo["num_vertices"]:
        print("Vértice não existe")
        return None
    return len(grafo["lista_adj"][v])
}
