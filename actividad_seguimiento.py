#Dada una lista de productos con su nombre, precio y categoría, realiza lo siguiente:
#-Filtra los productos que pertenecen a la categoría "tecnología".
#-Aplica un impuesto del 15% a sus precios.
#-Calcula la suma total de los precios después de aplicar el impuesto
#Utiliza las funciones map(), filter(), y reduce() para resolver cada paso
#*Utiliza también funciones lambda
lista = [("jabon",19000,"aseo"),("nevera",2000000,"tecnología"),("celular x",400000,"tecnología"),("closet",500000,"hogar"),("iPhone z",5000000,"tecnología"),("Lavadora",1500000,"tecnología")]
def filtroTecnologia(una_lista):
    listaNueva = list(filter(lambda x: x[2]=="tecnología",una_lista))
    return listaNueva
print(filtroTecnologia(lista))
def aplicarImpuesto(lista_tecnologia):
    listaNueva = list(map(lambda x:x[1]+(x[1]*0.15),lista_tecnologia))
    return listaNueva
print(aplicarImpuesto(filtroTecnologia(lista)))
from functools import reduce
def sumarPrecios(lista_precios):
    suma = reduce(lambda x,y: x + y,lista_precios)
    return suma
print(sumarPrecios(aplicarImpuesto(filtroTecnologia(lista))))