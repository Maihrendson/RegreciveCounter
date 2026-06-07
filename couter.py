import time

numero = int(input("Digite um número: "))

for i in range(numero, -1, -1):
    print(i)
    time.sleep(.5)