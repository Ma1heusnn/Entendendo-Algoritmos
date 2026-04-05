array = [2, 4, 1, 5, 7, 9, 8, 3]

## soma o numero de itens do array
def somaArray(array):
    if len(array) != 0:
        soma = 1 + somaArray(array[1:])
        return soma
    else:
        soma =  0
        return soma

print(somaArray(array))
        