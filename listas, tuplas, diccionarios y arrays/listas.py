#Las listas son colecciones ordenadas y mutables en Python.
#Pueden almacenar cualquier tipo de dato y se pueden modificar después de su creación.
mi_lista = [1,2,3,4,5]
print(mi_lista)
print(mi_lista[0])#acceder a un elemento
mi_lista[1] = "dos" #cambiamos el valor de un elemento
print(mi_lista)
mi_lista.append("seis")#agregamos un valor al final de la lista
print(mi_lista)
mi_lista.remove(3)#eliminamos un valor especifico de la lista
print(mi_lista)