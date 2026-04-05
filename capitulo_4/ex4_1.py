array = [2, 4, 1, 5, 7, 9, 8, 3]

#realiza a soma dos valores do array
def somaArray(array):
    if len(array) != 0:
        soma = array[0] + somaArray(array[1:])
        return soma
    else:
        soma =  0
        return soma

print(somaArray(array))
        