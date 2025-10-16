Alfa = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789áéíóúâêôã ,;._#*"-+'
def validar(texto,Alfa):
  for i in set(texto):
    if (i not in Alfa):
      return 0
  return 1
def cifrar(textoClaro,chave,Alfa):
  textoCifrado=''
  for i in range(len(textoClaro)):
    textoCifrado = textoCifrado+ Alfa[(Alfa.index(textoClaro[i]) +Alfa.index(chave[i%len(chave)]))%81]
  return textoCifrado

def decifrar(textoCifrado,chave,Alfa):
  textoClaro=''
  for i in range(len(textoCifrado)):
    textoClaro = textoClaro+ Alfa[(Alfa.index(textoCifrado[i]) -Alfa.index(chave[i%len(chave)]))%81]
  return textoClaro
op=0
while op ==0:
  texto = input('Informe um texto valido: ')
  op = validar(texto, Alfa)
op=0
while op ==0:
  chave = input('Informe uma Chave valida: ')
  op = validar(chave, Alfa)
op= 0
while op ==0:
  op = int(input('Gostaria de cifrar(1) ou decifrar(2)'))
  op = 0 if op not in [1,2] else op
if op == 1:
  print(f"Texto cifrado: {cifrar(texto,chave,Alfa)}")
else:
  print(f"Texto claro: {decifrar(texto,chave,Alfa)}")
