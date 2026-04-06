x = "Dr. Christopher Brooks"
print(x[4:15])
diccionario = {
    "Maikol Jenoveva": "jose peña", "Jude Bellingham":"Jorge Celedon", "Michael Cardoso":"Jobe Bellingham"
}
for name in diccionario:
    print(diccionario[name])
    import csv
    with open ("mpg.csv")as csvfile:
        mpg=list(csv.DictReader(csvfile))

print(mpg[0:3])


import re
string = 'bat, lat, mat, bet, let, met, bit, lit, mit, bot, lot, mot'
result = re.findall('b[ao]t', string)
print(result)
def l2_dist(a, b):
    result = ((a - b) * (a - b)).sum()
    result = result ** 0.5
    return result 
import numpy as np
import numpy as np

old = np.array([[1, 1, 1], [1, 1, 1]])
new = old
new[0, :2] = 0

print(old)
import re
s = 'ACAABAACAAAB'
result = re.findall('A{1,2}', s)
L = len(result)
print(L)