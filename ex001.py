'''DouglasAdams= 'o sentido da vida, do Universo e tudo mais é:'
vida= 42
print('Douglas Adams:', DouglasAdams, vida)'''

"""nota= float(input("digite sua nota:  "))
resultado= nota>=7
print(resultado)"""

'''frase= "olá, mundo!"
print(frase)'''

'''frase= "Eu sou feliz"
print(frase[1])'''

'''s1= 'logica de programação'
s1= s1+'e algoritmos'
print(s1)'''

'''s1= 'A' + '-' * 10 + 'b'
print(s1)'''

'''s1= 'A' + ' ' * 10 + 'B'
print(s1)'''

'''s1= '1' + ' ' * 10 +'b'
print(s1)'''

"""l1= 'linguagens de programação: '"Python" + '-'*5+ 'c' + '-' *5+ 'Java' + '-' * 5+ 'PHP'
print(l1)"""

''''nota= 8.5
s1= ' voce tirou %f na disciplina de algoritmos' %nota
print(s1)

nota= 8.5
s1= ' voce tirou %.2f na disciplina de algoritmos' %nota
print(s1)

nota= 8.5
s1= ' voce tirou %d na disciplina de algoritmos' %nota
print(s1)

#Marcadores de posição
# %d ou %i : Números inteiros
# %f : Números de ponto flutuante
#s : Strings

nota= 8.5
disciplina='algoritmos'
s1='voce tirou {} na disciplina de {}'.format(nota,disciplina)
print(s1)

nota= 8.5
disciplina= 'algoritmos'
s1= f'voce tirou {nota} na disciplina de {disciplina}'
print(s1)

CF= 'lasanha'
AN= 1999
RD= 1999/26
tudo=f"minha comida favorita é {CF}, nasci: {AN} e a divisão do meu ano de nascimento pelo meu aniversario: {RD}"
print(tudo)

CF= 'lasanha'
AN= 1999
RD= 1999/26
tudo="minha comida favorita é %s, nasci: %i e a divisão do meu ano de nascimento pelo meu aniversario: %.2f" %(CF,AN,RD)
print(tudo)

s1='logica de programação e algoritmos'
print(s1 [:])

s1= 'logica de programação e algoritmos'
tamanho= len(s1)
print(tamanho)

nome_completo= 'Larissa Alves Frazão'
Comparacao_logica= len(nome_completo) <= 15
print(Comparacao_logica)

#idade= input('qual sua idade?  ')
#print(idade)

#nome= input('qual seu nome?')
#print(f'seja bem vindo {nome}')

#nota= float(input('qual nota voce recebeu na diciplina?'))
#print(f'voce tirou {nota}. ')

x=1
y=1
z=x+y #2

x=x+2 #3
y=y-1 #0
z=x+y #3

x=y+1 #1
y=x-1 #2
z=x+y #2
print(z)
#-------------------------------------------------------------------------------------------

x= int (input('digite um número inteiro '))
y= int(input('digite um numero inteiro '))
res= 'o resultado da soma de {} com {} é {}.' .format(x,y,x+y)
print(res)
res= f'o resultado da soma de{x} com {y} é {x+y}'
print(res)
#-------------------------------------------------------------------------------------------

s1= 'ant'
s2= 'bat'
s3= 'cod'
res= 3* (s1 +' '+ s2 + ' ')
print(res)
#-------------------------------------------------------------------------------------------

s1= 'ant'
s2= 'bat'
s3= 'cod'
res= 3* (s1 + s2 + s3 + " ")
print(res)
#-------------------------------------------------------------------------------------------

preco= float(input('Digite o preço do produto?'))
percentual= float(input('Digite o percentual de desconto (0-100%):  '))

desconto= preco * (percentual/100)
final= preco - desconto

print (f'O preço do produto é {preco}, Desconto de {percentual}%')
print(f'Valor calculado de desconto {desconto}, Valor final do produto: {final}')
#-------------------------------------------------------------------------------------------

frase= input('Digite uma frase: ')
tam= len(frase)
print(frase[:int(tam/2)]) #Permite fatiar a frase ao meio

#-------------------------------------------------------------------------------------------

frase= input(' Digite uma frase:  ')
print(frase[-1:]) #Permite deixar apenas o útimo número

#-------------------------------------------------------------------------------------------

frase= input ('Digite uma frase: ')
tam= len(frase)
frase2= frase[:int(tam/2)]
print(frase2[-2:])

#-------------------------------------------------------------------------------------------

#Exercicio da aula 3 com if e else
print('Escolha o que deseja comprar')
print('1- Arroz')
print('2- Feijão')
print('2- macarrão')

produto= int(input('Escolha os itens'))
qnt= int(input('Quantidade?'))

if (produto == 1):
    pagar= qnt* 5.50
    print(f'Você comprou {qnt} de arroz. Total a pagar: {pagar}')
else:
    if (produto == 2):
        pagar= qnt* 7.50
        print(f'Você comprou {qnt} de feijão. Total a pagar: {pagar}')

    else:
        if (produto == 3):
            pagar = qnt * 6.50
            print(f'Você comprou {qnt} de macarrão. Total a pagar: {pagar}')

        else:
            print('Produto inexixtente!')
#-------------------------------------------------------------------------------------------

n1= float(input('Digite sua primeira nota'))
n2= float(input('Digite sua segunda nota'))
n3= float(input('Digite sua terceira nota'))
if n1 >=7 and n2 >=7 and n2>=7:
    print('Aluno aprovado')
else:
    print('Aluno reprovado')
#-------------------------------------------------------------------------------------------

nome= input('Digite seu nome')
idade= int(input('Digite sua idade'))
if nome == "Vinicius":
    print('Seja bem vindo Vinicius')
elif idade < 18:
    print('Voce não é Vinicius e é menor de idade')
elif idade > 100:
    print('Diferente de vc, vinicius não é imortal')
#-------------------------------------------------------------------------------------------

x = 1

while (x <= 20):

  print(x)

  x = x + 1
#-------------------------------------------------------------------------------------------

x = 1

print(x)

x = x + 1

print(x)

x = x + 1

print(x)

x = x + 1

print(x)

x = x + 1

print(x)
#-------------------------------------------------------------------------------------------

x = 0

while (x <= 99):

  print(x)

  x = x + 1
#-------------------------------------------------------------------------------------------

x = 0

while (x < 10):

  print(x)

  x = x + 1
#-------------------------------------------------------------------------------------------

x = 10

while x <= 1000:
    print(x)
    x = x + 1
#-------------------------------------------------------------------------------------------

x = 10
while x >= 0:
    print(x)
    x = x - 1

print("Fogo!")
#-------------------------------------------------------------------------------------------

inicial= int(input('qual numero quer que comece?'))
final= int(input('Qual numero quer que termine'))
x= inicial
while (x<= final):
    print(x)
    x= x+1
#-------------------------------------------------------------------------------------------

inicial= int(input('Qual vslor deseja inicial a contagem?'))
final= int(input('Qual valor deseja finalizar a contagem?'))
x= inicial
while (x <= final):
    #verifica se o numero é par
    if( x % 2== 0 ):
        print(x)
    x=x+1
#-------------------------------------------------------------------------------------------

#Verifica se o numero é par ou impar
par_ou_impar=int(input('digite um numero:'))
fim= int(input('Qual numero voce quer que encerre?'))
x=par_ou_impar
while(x <=fim):
    if (x % 2 == 0):
        print(x,'numero par')
    else:
        print(x,'numero impar')
    x= x+1
#-------------------------------------------------------------------------------------------
#verifica se o numero é ou não divisivel por 3
divisivel_por3=int(input('digite um numero:'))
fim= int(input('Qual numero voce quer que encerre?'))
x=divisivel_por3
while(x <=fim):
    if (x % 3 == 0):
        print(x,'numero divisivel por 3')
    else:
        print(x,'numero não é divisivel por 3')
    x= x+1

#--------------------------------------------------------------------------
numero=int(input('digite um numero:'))
x= 1
while (x <= 10):
    res= (x * numero)
    print(f'{numero}x{x}={res}')
    x= x + 1 

#--------------------------------------------------------------------------
idadeAna= 19
idadelarissa=26
res= not(idadeAna>idadelarissa)
print(res)

#--------------------------------------------------------------------------
p= True
res= not(p)
print(res)

#----------------------------------------------------------------------------
m= float(input('Digite sua média'))
if (m>=70):
    print('aprovado')
else:
    print('reprovado')

#-----------------------------------------------------------------------------

apol1= float(input('Nota da apol 1:  '))
apol2= float(input('Nota da apol 2:  '))
ap= float(input('Nota da atividade prática:  '))
po= float(input('Nota da prova objetiva:  '))
m= 0.15*apol1+0.15*apol2+0.4*ap+0.3*po
print(f'média:{m: .0f}')
if m<30:
    print('reprovado')
elif m>=30 and m<67:
    print('Em exame')
elif m>=67 and m<70:
    print('Aprovado por arredondamento')
else:
    print('Aprovado')

#----------------------------------------------------------------------------
rg= input('rg responda s/n:  ')
cpf= input('cpf responda s/n:  ')
if rg== 's' or cpf== 's':
    print('Entrada liberada')
else:
    print('Entrada não autorizada')

#-----------------------------------------------------------------------------

#Aula prática 1 Matemática aplicada a computação

a= 7
b=2
res= 7<2
print(res)
#----------------------------------------------------------------------------

p=True
q= True
r= False
res= not(p or r)
print(res)

#-------------------------------------------------------------------------------
senha= '705080'
res=(input('Digite sua senha: '))
if (res==senha):
    print('liberado')
else:
    print('Não liberado')
#-------------------------------------------------------------------------------------

print('liberação de financiamento imobiliário')
renda= int(input('Digite sua renda mensal liquida'  ))
comprome= int(input('Qual a porcentagem de financeamento ou emprestimos voce tem:  '))
if renda>=8500 and comprome <= 20:
    print('Aprovado')
else:
    print('Não aprovado')
    
#-------------------------------------------------------------------------------------

ap1= float(input('Digite sua nota da sua Atividade Pratica 1:   '))
ap2= float(input('Digite sua nota da sua Atividade Pratica 2:20   '))
po= float(input('Digite sua nota sua prova objetiva:    '))
m= ap1*0.20 + ap2*0.30 + po*0.50
print(f'{m: .0f} ')
if m<30:
    print('reprovado')
elif m>=30 and m<70:
    print('Em exame')
else:
    print('Aprovado')
    
#----------------------------------------------------------------------------
senha= int(input('Digite sua senha:  '))
if senha== 705080 or senha== 999999:
    print('Entrada liberada')
else:
    print('Entrada não liberada')

#-----------------------------------------------------------------------------
bin= hex(15487) [2:]
print(bin)

#----------------------------------------------------------------------------
import sys
print (sys.float_info.epsilon)

#---------------------------------------------------------------------------
a=2.3421e+02
b=3.5154e+02
c=a+b
print('%.10e' % c)

#----------------------------------------------------------------------------
for n in range (10):
    print(n)

#----------------------------------------------------------------------------
valores que começam em 3, terminam antes de 10 e com intervalo entre eles
igual a 2

for n in range (3, 10, 2): 
    print(n)
#------------------------------------------------------------------------------

x = 1

while (x <= 5):

  print(x)

  x = x + 1
  
#-----------------------------------------------------------------------------
x = 100

while (x <= 1000):

  print(x)

  x = x + 1
  
#--------------------------------------------------------------------
x = 10

while (x <= 1000):

  print(x)

  x = x + 1
  
#------------------------------------------------------------------
x = 10

while (x >= 0):

  print(x)

  x = x + -1
print('Fogo!')

#-----------------------------------------------------------------------------------------
soma = 0

cont = 1

while (cont <= 5):

  x = float(input(f'Digite a {cont}ª nota:'))

  soma = soma + x

  cont = cont + 1

print(f'Somatório: {soma}')

#-----------------------------------------------------------------------------------------------
x = int(input('Digite um valor:'))

y = int(input('Digite outro valor:'))

cont = 1

multi = 0

while (cont <= x):

  multi = multi + y

  cont = cont + 1

print(f'Resultado da multiplicação: {x}x{y}={multi}')

inicial = int(input('Digite um valor inicial:'))

final = int(input('Digite um valor final:'))

qtd_positivo = 0

qtd_par = 0

qtd_impar = 0

soma_positivo = 0

soma_par = 0

soma_impar = 0

i = inicial

if (inicial < final):

  while (i <= final):

    if (i > 0):
      qtd_positivo = qtd_positivo + 1

      soma_positivo = soma_positivo + i

    if (i % 2 == 0):

      qtd_par = qtd_par + 1

      soma_par = soma_par + i

    else:

      qtd_impar = qtd_impar + 1

      soma_impar = soma_impar + i

    i = i + 1
    
#---------------------------------------------------------------------------
  media_positivo = soma_positivo / qtd_positivo

  media_par = soma_par / qtd_par

  media_impar = soma_impar / qtd_impar

  print(f'Quantidade de valores positivos: {qtd_positivo}')

  print(f'Média de valores positivos: {media_positivo}')

  print(f'Quantidade de valores pares: {qtd_par}')

  print(f'Média de valores pares: {media_par}')

  print(f'Quantidade de valores impares: {qtd_impar}')

  print(f'Média de valores impares: {media_impar}')



else:

  print('Você digitou um valor inicial maior ou igual ao final. Encerrando o programa...')


#----------------------------------------------------------------------------------------

# Validando a entrada

x = int(input('Digite um valor maior do que zero: '))

while (x <= 0):

  x = int(input('Digite um valor maior do que zero: '))

print(f'Você digitou {x}. Encerrando o programa...')

#--------------------------------------------------------------------


print('Digite uma mensagem que irei repetir para você!')

print('Para encerrar escreva "sair".')

while True:

  texto = input('')

  print(texto)

  if texto == 'sair':

    break

print('Encerrando o programa...')

#---------------------------------------------------------------------------

while True:

  nome = input('Qual o seu nome?')

  if (nome != 'Lari'):

    continue # volta para inicio do laço

  senha = input('Qual a sua senha?')

  if (senha == 'Moto'):

    break # encerra o laço

print('Acesso concedido.')
#---------------------------------------------------------------------------------------
nome = ''

while not nome:

  # encerra o laço quando nome não estiver vazio

  nome = input('Digite seu nome:')

valor = int(input('Digite um número qualquer:'))

if valor: #Equivalente if valor != 0:

  print('Você digitou um valor diferente de zero.')

else:

  print('Você digitou zero.')

#-----------------------------------------------------------------------------------------

soma = 0

qtd_num = 0

x = 0

while True:

    x = int(input('Digite um valor inteiro: '))

    if x < 0:

        continue

    if not x:

        break

    soma += x

    qtd_num += 1

media = soma / qtd_num

print(f'A média dos valores digitados é: {media}')
#--------------------------------------------------------------------------------

for i in range(6):

  print(i)

#--------------------------------------------------------------------------------

for i in range(1,6,1):

  print(i)
# o 1 é o valor inicial do iterador, o 6 é o valor final do iterador e o 1 é o passo.

#--------------------------------------------------------------------------------

for i in range (10,0,-1):
  print(i)

#--------------------------------------------------------------------------------

#Crie um algoritmo para exibir na tela números de 10 a 1000.
for i in range (10,1001,1):
  print(i)

#--------------------------------------------------------------------------------

#Crie um algoritmo para exibir na tela uma contagem regressiva do lançamento de
#um foguete, iniciando em 10 até 0, e escrevendo após o 0, a palavra: Fogo!

for i in range (10,0,-1):
  print(i)
print('Fogo!')

#--------------------------------------------------------------------------------

frase = "Lógica de Programação e Algoritmos"

for i in range(0, len(frase), 1):

    print(frase[i])
#--------------------------------------------------------------------------------

frase = "Lógica de Programação e Algoritmos"

for i in range(0, len(frase), 1):

    print(frase[i], end='')

#--------------------------------------------------------------------------------

x=1
while(x<6):
    print(x)
    x=x+1
#--------------------------------------------------------------------------------


for i in range(1,7,1):
    print(i)
#----------------------------------------------------------------------------------

soma = 0

qtd = 0

for i in range(1,101):

  if (i % 2 == 0):

    soma += i

    qtd += 1

media = soma / qtd

print(f'A média dos pares de 0 até 100 é: {media}')
#----------------------------------------------------------------------------------

#2x for

for tabuada in range(1, 11, 1):

  print(f'TABUADA DO {tabuada}:')

  for i in range(1, 11, 1):

    print(f'{tabuada} x {i} = {tabuada * i}

#Para finalizarmos, podemos inclusive misturar while e for. A seguir, o laço externo
#foi implementado com while, e o interno com for (o inverso também seria válido).
#----------------------------------------------------------------------------------
#while + for

tabuada = 1

while tabuada <= 10:

  print(f'TABUADA DO {tabuada}:')

  for i in range(1, 11, 1):

    print(f'{tabuada} x {i} = {tabuada * i}')

  tabuada += 1
#----------------------------------------------------------------------------------

idade= int(input('Qual sua idade?'))
while(idade>0):
    sexo=input('Qual seu sexo? (M ou F).')'''

#----------------------------------------------------------------------------------

"""import numpy as np
v= np.array([[2,4,5,9]])
print(v)"""


"""import numpy as np

#Criando um array unidimensional
arr1d = np.array([1,2, 3, 4, 5])
print("Array 1d: ")
print(arr1d)

#Criando uma array bidimensional
arr2d= np.array([[1,2,3], [4,5,6], [7,8,9]])
print('array 2d: ')
print(arr2d)"""

#Comparar desempenho
import numpy
import time
start_time=time.time()
lista=[0] * 1000000000
end_time=time.time()
elapsed_time = end_time - start_time
print(f' o tempo para criação de uma lista com 1 milhão de zeros foi {elapsed_time}')






