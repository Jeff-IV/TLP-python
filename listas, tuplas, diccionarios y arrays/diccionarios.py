#Los diccionarios son colecciones no ordenadas de pares clave-valor.
#Son útiles para almacenar datos que se pueden identificar mediante una clave
mi_diccionario = { #creamos el diccionario con su clave y su valor para cada elemento
    "nombre": "Jude",
    "edad": 30,
    "ciudad": "Medellín"
}
print(mi_diccionario)
print(mi_diccionario["nombre"])#acceder a un valor por su clave
mi_diccionario["edad"] = 21 #modificamos un valor accediendo por su clave
print(mi_diccionario)
mi_diccionario["profesión"] = "futbolista" #añadiendo un nuevo par clave-valor
print(mi_diccionario)
del mi_diccionario["ciudad"] #eliminando un par accediendo por su clave
print(mi_diccionario)