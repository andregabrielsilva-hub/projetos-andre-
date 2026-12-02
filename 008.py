import random # numeros aleatórios
numeros = [10, 67, 7, 4, 3, 2, 1, 5, 6, 8, 9]
random.shuffle(numeros) # embaralha a lista
sorteado = numeros [0]
numeros.remove(sorteado)

print(f'Número sorteado: {sorteado}')
print(f'Lista Atualizada: {numeros}')
