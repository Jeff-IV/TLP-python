#Los arreglos en Python son gestionados mediante el módulo array.
#Son más eficientes en memoria que las listas, pero solo pueden almacenar elementos de un solo tipo
import array as ar
mi_arreglo = ar.array("i",[1,2,3,4,5])#creando un arreglo de enteros con signo
print(mi_arreglo)
print(mi_arreglo[2])#accediendo a un elemento
mi_arreglo[0] = 10 #modificando un elemento según su posición
print(mi_arreglo)
mi_arreglo.append(6)#agregando un elemento al final del arreglo
print(mi_arreglo)