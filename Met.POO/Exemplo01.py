class Microondas:
  MARCA = 'Eletrolux'
  MATERIAL = 'Inox'
  COR = 'Branco'
  VOLTAGEM = '120V'
  TAMANHO = '80x50CM'
  BATERIA = False

  def esquentar():
    print('Descongelar alimentos...')

  def relogio():
    print('Marca Hrs atualizada...')

  def alarme():
    print('Alerta de aviso...')

  def temp():
    print('Definir tempo ou alarme...')

  def somar(s1, s2):
    return s1 + s2

    
print(Microondas.MARCA)

Microondas.esquentar()

somado = Microondas.somar(3, 9)
print(somado)