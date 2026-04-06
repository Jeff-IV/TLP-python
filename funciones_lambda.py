impar = lambda numero: numero%2 !=0 #verificar si un numero es para o impar
print(impar(3))

farenheit = lambda celsius: celsius*1.8 + 32 #pasar de celcius a Farenheit
print(farenheit(23))

suma = lambda x,y: x+y
print(suma(5,4))

cubo = lambda numero: pow(numero,3)
print(cubo(5))

impar2 = lambda numero: numero%2 !=0
print(impar2(2))

f4 = lambda cadena: cadena[::-1]
print(f4("Circunferencia"))

pordos = lambda n: n*2
print(pordos(2))

lista1 = [1,2,3,4,5,6,7,8,9,10]
print(list(map(lambda x: x*5,lista1)))
x=8
y=x
x=10
print(y)
#funciones de orden superior
def p(algo): return print(algo)
def multiplo_seis(f,g,i): return f(i) & g(i)
multiplo_dos = lambda i: (i%2 == 0)
multiplo_tres = lambda i: (i%3 == 0)
p(multiplo_dos(6))
p(multiplo_tres(6))
p(multiplo_seis(multiplo_dos,multiplo_tres,6))
dominio = range(1,11)
p(list(dominio))
f=lambda x: multiplo_seis(multiplo_dos,multiplo_tres,x)
p(list(map(f,list(dominio))))
#ejemplo funcion map()
mediciones_cm = [10,20,30,40,50,60]
listaMedidas_mts = list(map(lambda medida: medida/100 , mediciones_cm))
listaMedidas_mm = list(map(lambda medida: medida * 10, mediciones_cm))
print("Mediciones Iniciales en cm: " , mediciones_cm)
print("Equivalentes en mts: ", listaMedidas_mts)
print("Equivalentes en mm: ", listaMedidas_mm)
def doblar(numero): return numero*2
numeros= [2,5,10,23,50,33]
dobles =list(map(doblar,numeros))
print(dobles)
#ejemplos funcion sorted(), que retorna los elementos de una lista de forma ascendente
desorden = [("g",9), ("f",13), ("b",2), ("a",6)]
#se ordena el primer elemento de la tupla de manera ascendente 
print(sorted(desorden,key=lambda x:x[0]))
#se ordena por el segundo elemento de la tupla de manera ascendente
print(sorted(desorden,key=lambda x:x[1]))
#iterables en Python - Enumerate
str = "Python"
for idx, ch in enumerate(str):
    print("index is %d and character is %s" \
           % (idx,ch))
L = [("Santiago",20),("Juan",24),("Claudia",21)]
for idx, val in enumerate(L):
    nombre = val[0]
    edad = val[1]
    print("El indice es %d, nombre es %s, y edad es %d" \
          % (idx, nombre, edad))
#funciones de orden superior (cont)
def invertir(p): return p[::-1]
def comparar(a,b): return a==b
def palindromo(c, invertir): return comparar(c, invertir(c))
def p(algo): return print(algo)
casos_prueba = ["espalindromo","allivesasevilla","acasohubobuhosaca","alatorrederrotala"]
p(list(casos_prueba))
f = lambda c: palindromo(c,invertir)
p(type(f))
p(list(map(f,casos_prueba)))
#ejemplos funcion filter()
valores = [1,2,3,4,5,6,7,8,9,10]
pares = list(filter(lambda x:x%2 == 0,valores))
impares = list(filter(lambda x:x%2 != 0, valores))
print("valores: ",valores)
print("valores pares: ",pares)
print("valores impares: ",impares)
#ejemplos funcion reduce()
from functools import reduce #MUY IMPORTANTE RECORDAR QUE HAY QUE IMPORTARLO
lista = range(1,10) 
p(lista)
p(list(lista))
p(reduce(lambda x,y:x+y,lista))
p(reduce(lambda x,y:x-y,lista))
lista1 = lista[::-1]
p(list(lista1))
p(reduce(lambda x,y:x-y,lista1))
p(reduce(max,lista))
p(reduce(min,lista))
#RECURSIVIDAD EN PYTHON
def factorial(numero):
    if numero == 1:
        return 1
    else:
        fact = numero *factorial(numero-1)
        return fact
facto = factorial(50)
p("cálculo de factorial de 50 = %d" %facto)
#ejemplo uso de yield
def generador(N):
    for i in range(N):
        yield i
p(list(generador(10)))
multiplo_3 = lambda x:x%3 == 0
def multiplo_tres(N):
    for i in range(N):
        yield multiplo_3(i)
p(list(multiplo_tres(10)))
def multiplo_tres_2(N):
    for i in range(N):
        if multiplo_3(i):
            yield i
p(list(multiplo_tres_2(10)))   
p("ingrese un numero:")
numero = int(input())
rango = list(range(1,numero+1))
factorial_reduce = reduce(lambda x,y: x*y,rango)
print(factorial_reduce)