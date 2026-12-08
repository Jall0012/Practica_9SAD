import numpy as np
##################### EXPERTO 1 #####################
valoracionesexp1 = np.array([
    [429, 4, 4.5, 8],
    [649, 4, 3.5, 12],
    [459, 5, 3.3, 3],
    [419, 3.5, 4.7, 9],
    [519, 4.8, 4.1, 14]
])
pesosexp1 = np.array([0.35, 0.35, 0.15, 0.15])
grupoexp1 = np.array([0.25, 0.45, 0.1, 0.1])
opinionesexp1 = np.array([0.3, 0.35, 0.2, 0.15])

valoracionesexp1[:, 0] = (valoracionesexp1[:,0].max(axis =0)-valoracionesexp1[:,0])/(valoracionesexp1[:,0].max(axis =0) - valoracionesexp1[:,0].min(axis =0))
valoracionesexp1[:,1:] = (valoracionesexp1[:, 1:] - valoracionesexp1[:, 1:].min(axis=0)) / (valoracionesexp1[:, 1:].max(axis=0) - valoracionesexp1[:, 1:].min(axis=0))
valoracionesexp1[:, 0] = (np.exp( valoracionesexp1[:, 0]**3) - 1) / (np.exp(1) - 1)
##################### EXPERTO 2 #####################
valoracionesexp2 = np.array([
    [429, 5.0, 4.65, 8],
    [649, 4.0, 3.5, 12],
    [459, 4.0, 4.3, 3],
    [419, 2.5, 4.3, 9],
    [519, 3.8, 4.7, 14]
])
pesosexp2 = np.array([0.35, 0.35, 0.15, 0.15])
grupoexp2 = np.array([0.5, 0.25, 0.15, 0.1])
opinionesexp2 = np.array([0.4, 0.25, 0.25, 0.1])

valoracionesexp2[:, 0] = (valoracionesexp2[:,0].max(axis =0)-valoracionesexp2[:,0])/(valoracionesexp2[:,0].max(axis =0) - valoracionesexp2[:,0].min(axis =0))
valoracionesexp2[:,1:] = (valoracionesexp2[:, 1:] - valoracionesexp2[:, 1:].min(axis=0)) / (valoracionesexp2[:, 1:].max(axis=0) - valoracionesexp2[:, 1:].min(axis=0))
valoracionesexp2[:, 0] = (np.exp( valoracionesexp2[:, 0]**2) - 1) / (np.exp(1) - 1)
##################### EXPERTO 3 #####################
valoracionesexp3 = np.array([
    [429, 3.0, 3.65, 8],
    [649, 4.4, 4.5, 12],
    [459, 4.5, 2.3, 3],
    [419, 4.5, 3.3, 9],
    [519, 3.8, 4.8, 14]
])
pesosexp3 = np.array([0.35, 0.35, 0.15, 0.15])
grupoexp3 = np.array([0.25, 0.45, 0.1, 0.1])
opinionesexp3 = np.array([0.3, 0.35, 0.2, 0.15])

valoracionesexp3[:, 0] = (valoracionesexp3[:,0].max(axis =0)-valoracionesexp3[:,0])/(valoracionesexp3[:,0].max(axis =0) - valoracionesexp3[:,0].min(axis =0))
valoracionesexp3[:,1:] = (valoracionesexp3[:, 1:] - valoracionesexp3[:, 1:].min(axis=0)) / (valoracionesexp3[:, 1:].max(axis=0) - valoracionesexp3[:, 1:].min(axis=0))
valoracionesexp3[:, 0] = (np.exp( valoracionesexp3[:, 0]**4) - 1) / (np.exp(1) - 1)

##################### Totales #####################
valoraciones = np.array([valoracionesexp1,valoracionesexp2,valoracionesexp3])
pesos = np.array([pesosexp1,pesosexp2,pesosexp3])
grupo = np.array([grupoexp1,grupoexp2,grupoexp3])
opiniones = np.array([opinionesexp1,opinionesexp2,opinionesexp3])


W = pesos * grupo
W = np.sum(W , axis= 0)
W = W / (np.sum(grupo,axis = 0))
W = W / np.sum(W)

Q = valoraciones * opiniones[:,np.newaxis,:]
Q = np.sum(Q , axis = 0)
Q = Q / (np.sum(opiniones,axis = 0))

U = Q*W
U = np.sum(U , axis = 1)
U = U / (np.sum(W,axis=0))

print(U)