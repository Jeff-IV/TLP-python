#https://www.kaggle.com/datasets/jefersongarciaangel/datos-random-del-lol
import pandas as pd
df = pd.read_csv("datosRandomLol.csv")
print(df)
print(df.shape)
print(df.dtypes)
print(df.columns)
print(df.values)
print(df.head())
print(df.tail())
print(df.rename(columns={"Hogar":"Nación"}))
print(df[25:29])
print(df.iloc[4:8, [0,2,3]])
print(df.loc[0:5,["Campeon","Hogar"]])
print(df.drop(4).head())
df_duplicado = df.copy()
del df_duplicado["Año de salida"]
print(df_duplicado)
df = df.set_index("Año de salida")
print(df.head(2))
df = df.reset_index()
print(df.head(2))
df["Campeon"][0] = "Draven"
print(df)
print(df["Campeon"] == "Draven")
print(df[df["Campeon"]== "Draven"])
print(df[(df["Año de salida"] == 2009) | (df["Año de salida"] == 2012)].count())
print(df.dropna())
campeonesLol2009 = df[df["Año de salida"] == 2009]
print(campeonesLol2009)
import numpy as np
print(np.sum(campeonesLol2009["Porcentaje de pickeo"]))
print(np.mean(campeonesLol2009["Porcentaje de pickeo"]))