

#DICIONARIOS
try:
#ATRIBUINDO VALORES:
	dicio = {'nome':'dom', 'idade':'31', 'formacao':'Superior Tecnologo ADS TI'}


#BUSCANDO VALORES
	print (40* '-')
	print (dicio)
	print (dicio.get('nome'))
	print (dicio['idade'])
	print (dicio['formacao'])
	print (40* '-')

#REMOVER ELEMENTO PASSANDO O VALOR:

	dicio.pop('idade')
	print (40*'-')
	print (dicio)


#LISTAR AS CHAVES SEM OS VALORES:
	print (dicio.keys())

#LISTAR VALORES SEM AS CHAVES:
	print (dicio.values())

#LIMPAR TUDO:
# dicio.clear()

except ValueError as erro:
        print (erro)





