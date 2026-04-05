array = [2, 4, 1, 15, 7, 9, 8, 3]

## descobre o maior valor de um array
def maiorValorArray(array):
    if len(array) > 1:
        restoArray =  maiorValorArray(array[1:])
        if array[0] > restoArray:
            return array[0]
        else:
            return restoArray
    else:
        return array[0]        

print(maiorValorArray(array))