import numpy as np      


# EXERCICIO 1
# Crie um array NumPy com valores de 0 a 10 (inclusive)

# COM SEQUENCIA DE NUMEROS PARES USANDO BOOLEANO E %

# # Array de 0 a 11
# seq = np.arange(11)
# print(seq)  # [0 1 2 3 4 5 6 7 8 9]
# pares = seq[seq % 2 == 0]
# # Filtrando apenas os números pares
# print(pares)  # [0 2 4 6 8 10]


# EXERCICO 2
# Crie uma matriz 3x3 e exiba a diagonal principal
# matriz = np.array([
#  [1, 2, 3],
#  [4, 5, 6],
#  [7, 8, 9]
# ])


# np.arange(1, 10).reshape(3, 3) 
# # exibir diagonal principal usando np.arange, respashe e np.diagonal

# diagonal_principal = np.diag(matriz)
# print("Diagonal Principal:", diagonal_principal)




# EXERCICIO 3
# CALCULE MEDIA, MINIMO E MAXIMO DE UM ARRAY DE NOTAS 
# notas = np.array([7.5, 8.0, 6.5, 9.0, 5.5])
# media = np.mean(notas)
# minimo = np.min(notas)
# maximo = np.max(notas)
# print("Média:", media)
# print("Mínimo:", minimo)    
# print("Máximo:", maximo)


# EXERCICIO 4
# CRIE 2 ARRAYS E FAÇA OPERACOES MATEMATICAS ENTRE ELES
# array1 = np.array([1, 2, 3])
# array2 = np.array([4, 5, 6])
# soma = array1 + array2
# subtracao = array1 - array2
# multiplicacao = array1 * array2
# divisao = array1 / array2
# print("Soma:", soma)
# print("Subtração:", subtracao)
# print("Multiplicação:", multiplicacao)
# print("Divisão:", divisao)


# EXERCICIO 5
# GERE 50 NUMEROS IGUALMENTE ESPAÇADOS ENTRE 0 E 5 E MOSTRE O PRIMEIRO E O ULTIMO ELEMENTO 
# array_espacado = np.linspace(0, 5, 50)
# print("Primeiro elemento:", array_espacado[0])
# print("Último elemento:", array_espacado[-1])
