#funcion de carga y flujo secuencial
def cargar_datos():
    lista = [2,5,8,9,10]
    return lista

#filtrar elementos(lista)
def filtrar_elementos(lista):
    lista_filtrada = []
    for elemento in lista:
        if elemento > 5:
            lista_filtrada.append(elemento)
    return lista_filtrada

#procesar calculos (lista)
def procesar_calculos(lista):
    suma=0
    for elemento in lista:
        suma += elemento
    return suma

#ordenar lista(lista)
def ordenar_lista(lista):
    lista_ordenada = lista.copy()
    for i in range(len(lista_ordenada)):
        for j in range(i + 1, len(lista_ordenada)):
            if lista_ordenada[i] > lista_ordenada[j]:
                lista_ordenada[i], lista_ordenada[j] = lista_ordenada[j], lista_ordenada[i]     
    return lista_ordenada




print("--BLOQUE PRINCIPAL--")


lista_datos = cargar_datos()
print("Lista de datos:", lista_datos)
lista_filtrada = filtrar_elementos(lista_datos)
print("Lista filtrada:", lista_filtrada)
suma = procesar_calculos(lista_filtrada)
print("Suma de elementos filtrados:", suma)
lista_ordenada = ordenar_lista(lista_filtrada)
print("Lista ordenada:", lista_ordenada)