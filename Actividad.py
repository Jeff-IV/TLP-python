#(1.0) Una empresa busca generar códigos únicos para sus productos utilizando letras, dígitos
#y caracteres especiales dadas las siguientes restricciones:
#a. Letras: P, Q, R, W, X , Y, Z
#b. Dígitos: 9, 8, 7, 6, 5
#c. Especiales: _, #, &, %
#Los códigos generados constan de: palabra “REF-” seguido de 2 dígitos, 4 letras y 1 carácter
#especial, ej: REF-86PQXY%. Encuentre todos los posibles códigos y retorna el tamaño de la lista.
import itertools
letras = ['P', 'Q', 'R', 'W', 'X', 'Y', 'Z']
digitos = ['9', '8', '7', '6', '5']
especiales = ['_', '#', '&', '%']
combinaciones = itertools.product(digitos, digitos, letras, letras, letras, letras, especiales)
codigos = ["REF-" + "".join(combinacion) for combinacion in combinaciones]
print(f"Tamaño de la lista: {len(codigos)}")
print(codigos[0:10])
#(2.0) Crear un generador que produzca números primos de forma infinita, pero con la
#posibilidad de limitar la cantidad de resultados usando un iterador externo
#a. Implementar un generador que devuelva números primos de manera infinita.
#b. El generador no debe calcular todos los primos de golpe, sino que debe generar un
#número primo y "pausarse" hasta la siguiente solicitud.
#c. Permitir que un iterador externo controle cuántos números primos desea obtener
def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
def generador_primos():
    num = 2
    while True:
        if es_primo(num):
            yield num
        num += 1
def obtener_n_primos(n):
    generador = generador_primos()
    return [next(generador) for _ in range(n)]
primos = obtener_n_primos(int(input("Cuántos números primos desea ver? ")))
print(primos)
#(2.0) Utilizar el siguiente dataset:
#https://www.kaggle.com/datasets/shreyanshverma27/imdb-horror-chilling-movie-dataset?resource=download
#a. •Importar el dataset
#b. Imprimir los primeros 5 datos
#c. Encontrar la longitud del dataset
#d. Imprimir los encabezados
#e. Obtener un sub dataFrame con películas desde 1980 hasta la actualidad
#f. Dado el sub data Frame anterior: encontrar la película más corta, la menos rentable
#y el promedio de duración
#g. Encontrar la desviación estándar de las calificaciones de la película en el sub
#dataFrame • Encontrar el promedio de votos agrupados género
#h. Encontrar los directores y el número de ocurrencias en el dataset, ordenados
#descendentemente
#i. Encontrar la películas mejor calificadas y que pertenezcan incluyan estos 3 géneros
#(Horror, Mystery, Sci-Fi)
import pandas as pd
df = pd.read_csv("HorrorMoviesIMDb.csv")
print("Primeros 5 datos:")
print(df.head())
longitud = len(df)
print("\nLongitud del dataset:", longitud)
print("\nEncabezados del dataset:")
print(df.columns)
sub_df = df[df['Movie Year'] >= 1980].copy()  
sub_df['Gross'] = pd.to_numeric(sub_df['Gross'].replace({'\\$': '', 'M': '', ',': ''}, regex=True), errors='coerce')
sub_df['Votes'] = pd.to_numeric(sub_df['Votes'].replace({',': ''}, regex=True), errors='coerce')
pelicula_mas_corta = sub_df.loc[sub_df['Runtime'].idxmin()]
pelicula_menos_rentable = sub_df.loc[sub_df['Gross'].idxmin()]
promedio_duracion = sub_df['Runtime'].mean()
print("\nPelícula más corta:", pelicula_mas_corta['Movie Title'])
print("Menos rentable:", pelicula_menos_rentable['Movie Title'])
print("Promedio de duración:", promedio_duracion)
desviacion_estandar_calificaciones = sub_df['Rating'].std()
print("\nDesviación estándar de las calificaciones:", desviacion_estandar_calificaciones)
promedio_votos_por_genero = sub_df.groupby('Genre')['Votes'].mean()
print("\nPromedio de votos agrupados por género:")
print(promedio_votos_por_genero)
conteo_directores = df['Director'].value_counts()
print("\nDirectores y su número de ocurrencias (ordenados):")
print(conteo_directores)
mejores_peliculas = sub_df[sub_df['Genre'].str.contains('Horror|Mystery|Sci-Fi', na=False)]
mejor_pelicula = mejores_peliculas.loc[mejores_peliculas['Rating'].idxmax()]
print("\nPelícula mejor calificada en Horror, Mystery y Sci-Fi:", mejor_pelicula['Movie Title'])