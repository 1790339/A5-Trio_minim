
def minTrioDegree(n: int, edges: list[list[int]]) -> int:
    adj = [[False] * n for _ in range(n)] # Crear la matriu d'adjacència
    degree = [0] * n # Guardar el grau de cada node
    for u, v in edges: # Omplir la matriu i calcular els graus
        u -= 1
        v -= 1
        adj[u][v] = True
        adj[v][u] = True
        degree[u] += 1
        degree[v] += 1
    
    min_degree = float('inf') # Buscar el trio de grau mínim
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if adj[i][j] and adj[i][k] and adj[j][k]: #Comprovar si formen un trio
                    trio_degree = degree[i] + degree[j] + degree[k] - 6 # Calcular el grau del trio
                    min_degree = min(min_degree, trio_degree)

    if min_degree == float('inf'):
        return -1

    return min_degree
