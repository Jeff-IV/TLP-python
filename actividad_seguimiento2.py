#Desarrolla un script en Python para gestionar datos sobre especies en un parque nacional, utilizando listas, tuplas, diccionarios y arreglos.
#Requisitos:
#Crear un diccionario con especies, donde cada clave sea el nombre de la especie y el valor una tupla con el tipo de especie, la cantidad observada y el hábitat principal. Imprimir el diccionario.
#biodiversidad = {
#    "Águila Real": ("animal", 5, "montañas"),
#    "Roble": ("planta", 20, "bosques")
#}
#Implementar funciones para:
#Actualizar la cantidad de una especie en el inventario.
#Cambiar el hábitat de una especie.
#Listar especies por tipo ("animal" o "planta").
#Calcular el total de individuos observados.
#Arreglos:
#Usa la biblioteca array para crear un arreglo con las cantidades observadas de todas las especies.
#Calcula y muestra la cantidad promedio de individuos observados utilizando este arreglo.
biodiversidad = {
    "Águila Real": ("animal", 5, "montañas"),
    "Roble": ("planta", 20, "bosques"),
    "Leopardo":("animal",2,"sabanas"),
    "Pez Globo":("animal",12,"oceano"),
    "Puma":("animal",3,"bosques"),
    "Pino":("planta",15,"montañas"),
    "Palmera":("planta",8,"playas"),
    "Chimpance":("animal",5,"bosques")
}
print(biodiversidad)
def actualizarDiccionario(nombre,tupla):
    biodiversidad[nombre] = tupla
actualizarDiccionario("Girasol",("planta",8,"bosques"))
print(biodiversidad)
def actualizarCantidad(especie,nueva_cantidad):
    a,b,c = biodiversidad[especie] 
    biodiversidad[especie] = (a,nueva_cantidad,c)
actualizarCantidad("Leopardo",5)
print(biodiversidad)
def cambiarHabitat(especie,nuevoHabitat):
    a,b,c = biodiversidad[especie]
    biodiversidad[especie] = (a,b,nuevoHabitat)
cambiarHabitat("Palmera","desiertos")
print(biodiversidad)
def listarEspecies():
    ListadoPlanta = list(filter(lambda x:x[1][0]=="planta",biodiversidad.items()))
    listadoAnimal = list(filter(lambda x:x[1][0]=="animal",biodiversidad.items()))
    return ListadoPlanta,listadoAnimal
lista_planta,lista_animal = listarEspecies()
print(lista_planta)
print(lista_animal)
from functools import reduce
def totalIndividuosEncontrados():
    lista = list(map(lambda x:x[1][1],biodiversidad.items()))
    listaNueva =reduce(lambda x,y:x+y,lista)
    return listaNueva
print(totalIndividuosEncontrados())
import array as ar
arreglo = ar.array("I",map(lambda x:x[1][1],biodiversidad.items()))
print(arreglo)
def promedioIndividuosObservados():
    promedio = (reduce(lambda x,y:x+y,arreglo))/len(arreglo)
    return promedio
print(promedioIndividuosObservados())