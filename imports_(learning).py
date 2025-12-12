from math import pi

raio=int(input("Qual é o raio do círculo?"))
area = pi * raio**2
arredondamento = round(area, 2)
print("Entrada:",raio,"\nA área do círculo com raio",raio,"é",arredondamento)