
#LISTA VÁZIA
carros = []

#METODOS DE ADICIONAR ELEMENTOS

carros.append('bmw')

carros.append('evoke')

print(carros)

#PASSANDO OS VALORES NA CRIAÇÃO

carros = ['BMW', 'EVOKE']

#PEGANDO VALOR POR ELEMENTO

carros[0], carros[1]

#INSERINDO VALOR POR POSIÇÃO

carros.insert(1, 'MECA')

# METODOS DE REMOVER ELEMENTOS

carros.pop()

del carros[0]

carros.remove('EVOKE')

#ENCONTRAR A QUANTIDADE DE ELEMENTO X

carros.count('BMW')

#ORGANIZA EM ORDEM ALFANUMERICOS

carros.sort()

#REVERTER A LISTA

carros.reverse()