print ('Programa para calcular IMC')

nome = input ("Qual é o seu nome?")
print (f'Seja bem vindo {nome}')
idade = input ('Quantos anos você tem?')
print (f'Ah, que legal, você tem {idade} anos')
print (f'vou fazer mais algumas perguntas e ja seguimos com o seu atendimento')
dia = input ('Em que dia você nasceu?')
Mes = input ('Em que mês você nasceu?')
ano = input ('Em que ano você nasceu?')
print (f'{dia} - {Mes} - {ano}')

soma_real = int(dia) + int(ano)
print (soma_real)

peso = float(input ('Quanto você pesa?'))
print (f'Muito bem {nome} só mais algumas perguntas')
altura = float  (input ('Qual é a sua Altura?'))

total = (peso / altura**2)
print (f' {total} Este é o seu IMC')

if total < 18.5:
    print ('Classificação: Magreza')
elif 18.5 <= total <= 24.9:
    print ('Classificação: Normal')
elif 24.9 <= total <= 30:
    print ('Classificação: Spbrepeso')
else:
    print ('Classificação: obesidade')
    