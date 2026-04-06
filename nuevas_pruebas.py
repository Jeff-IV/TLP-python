import re

def logs():
    # Leer el archivo logdata.txt
    with open("logdata.txt", "r") as file:
        logdata = file.readlines()
    
    # Lista para almacenar los diccionarios con los datos del log
    log_list = []
    
    # Expresión regular para extraer los datos relevantes de cada línea
    log_pattern = r'(?P<host>\d+\.\d+\.\d+\.\d+)\s+-\s+(?P<user_name>\S+)\s+\[(?P<time>[^\]]+)\]\s+"(?P<request>[^"]+)"'
    
    # Procesar cada línea del archivo de logs
    for line in logdata:
        match = re.match(log_pattern, line)
        if match:
            # Crear un diccionario con los datos extraídos de cada coincidencia
            log_dict = {
                "host": match.group("host"),
                "user_name": match.group("user_name"),
                "time": match.group("time"),
                "request": match.group("request")
            }
            # Agregar el diccionario a la lista de logs
            log_list.append(log_dict)

    return log_list

# Ejecuta la función logs() y almacena los resultados


# Comprobar que la longitud de las entradas es correcta
assert len(logs()) == 979, f"El número total de entradas no coincide. Encontradas: {len(logs())}"

# Comprobar que un elemento específico está en los resultados
one_item = {'host': '146.204.224.152',
            'user_name': 'feest6811',
            'time': '21/Jun/2019:15:45:24 -0700',
            'request': 'POST /incentivize HTTP/1.1'}

assert one_item in logs(), "Este elemento debería estar en los resultados del log, revisa el formato"

import pandas as pd
sdata = {'Ohio': 35000, 'Texas': 71000, 'Oregon': 16000, 'Utah': 5000}
obj1 = pd.Series(sdata)
states = ['California', 'Ohio', 'Oregon', 'Texas']
obj2 = pd.Series(sdata, index=states)
obj3 = pd.isnull(obj2)
print(obj3['California'])
import math 
print(math.isnan(obj2['California']))
#print(obj2['California'] == None)
x  = obj2['California']
print(obj2['California'] != x)
import pandas as pd
d = {'1': 'Alice','2': 'Bob','3': 'Rita','4': 'Molly','5': 'Ryan'}
S = pd.Series(d)
#print(S.loc[0:2])
#print(S.iloc[0:3])
#print(S.iloc[0:2])
#print(S.loc[0:3])
import pandas as pd
s1 = pd.Series({1: 'Alice', 2: 'Jack', 3: 'Molly'})
s2 = pd.Series({'Alice': 1, 'Jack': 2, 'Molly': 3})

print(s1.loc[1])
print(s2.iloc[1])
print(s2.loc[1])
print(s2[1])