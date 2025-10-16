# Contador de Cliques em um Botão (Simulado)
# Simule um contador que pergunte quantas vezes o botão foi clicado 
# e mostre mensagens como “Clique 1 registrado”, “Clique 2 registrado” até o número informado.

import os


contador = 0
quantoquer = 1

pergunta = int(input("Quantas vezes o botão foi clicado? "))

if pergunta < 0:
    print("Número inválido")
    os._exit(0)

while contador != pergunta:
    contador += 1
    print("Clique", contador, "registrado!")
    if contador == pergunta:
        print("Número de cliques máximo alcançado.")
        break
