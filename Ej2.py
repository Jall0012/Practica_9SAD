import numpy as np

##################### EXPERTO 1 #####################
criteriosexp1 = np.array([
    [1, 3, 7, 8],
    [1/3, 1, 3, 6],
    [1/7, 1/3, 1, 3],
    [1/8, 1/6, 1/3, 1]
])

compradoresexp1 = np.array([
    [1, 8, 6],
    [1/8, 1, 1/3],
    [1/6, 3, 1]
])

visibilidadexp1 = np.array([
    [1, 5, 1/3],
    [1/5, 1, 1/7],
    [3, 7, 1]
])

competenciaexp1 = np.array([
    [1, 1/7, 1/2],
    [7, 1, 4],
    [2, 1/4, 1]
])

costoexp1 = np.array([
    [1, 1/8, 1/4],
    [8, 1, 3],
    [4, 1/3, 1]
])

##################### EXPERTO 2 #####################
criteriosexp2 = np.array([
    [1, 5, 3, 8],
    [1/5, 1, 6, 4],
    [1/3, 1/6, 1, 2],
    [1/8, 1/4, 1/2, 1]
])

compradoresexp2 = np.array([
    [1, 9, 5],
    [1/9, 1, 3],
    [1/5, 1/3, 1]
])

visibilidadexp2 = np.array([
    [1, 1/5, 1/6],
    [5, 1, 1/5],
    [6, 5, 1]
])

competenciaexp2 = np.array([
    [1, 2, 7],
    [1/2, 1, 6],
    [1/7, 1/6, 1]
])

costoexp2 = np.array([
    [1, 1/4, 1/8],
    [4, 1, 3],
    [8, 1/3, 1]
])
##################### EXPERTO 3 #####################
criteriosexp3 = np.array([
    [1, 1/2, 1/3, 3],
    [2, 1, 3, 6],
    [3, 1/3, 1, 8],
    [1/3, 1/6, 1/8, 1]
])

compradoresexp3 = np.array([
    [1, 2, 3],
    [1/2, 1, 1/7],
    [1/3, 7, 1]
])

visibilidadexp3 = np.array([
    [1, 1/4, 1/2],
    [4, 1, 3],
    [2, 1/3, 1]
])

competenciaexp3 = np.array([
    [1, 9, 5],
    [1/9, 1, 3],
    [1/5, 1/3, 1]
])

costoexp3 = np.array([
    [1, 1/4, 1/5],
    [4, 1, 3],
    [5, 1/3, 1]
])

################ Fin #############################
criterios = (criteriosexp1 * criteriosexp2 * criteriosexp3)**(1/3)

compradores = (compradoresexp1 * compradoresexp2 * compradoresexp3)**(1/3)
visibilidad = (visibilidadexp1 * visibilidadexp2 * visibilidadexp3)**(1/3)
competencia = (competenciaexp1 * competenciaexp2 * competenciaexp3)**(1/3)
costo = (costoexp1 * costoexp2 * costoexp3)**(1/3)

pesos = np.prod(criterios,axis=1) ** (1/4)
pesos = pesos/np.sum(pesos)

comp = np.prod(compradores,axis=1) ** (1/3)
comp = comp / np.sum(comp)

vis = np.prod(visibilidad, axis=1) ** (1/3)
vis = vis / np.sum(vis)

compet = np.prod(competencia,axis = 1) ** (1/3)
compet = compet / np.sum(compet)

cost = np.prod(costo,axis=1) ** (1/3)
cost = cost / np.sum(cost)

cr = np.array([comp,vis,compet,cost])

sol = pesos * cr.T

sol = np.sum(sol, axis=1)

print(sol)