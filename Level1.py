import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

animales = {
    "Animales": ["Leon", "Elefante", "Jirafa", "Tigre", "Zebra", "Oso"],
    "Ejemplares": [4, 2, 5, 3, 7, 1]
}

df_animales = pd.DataFrame(animales)
print(df_animales)

plt.figure(figsize=(7, 4))
plt.bar(df_animales["Animales"], df_animales["Ejemplares"])
plt.title("Nombre de ejemplares en el zoo")
plt.xlabel("Animales")
plt.ylabel("Ejemplares")
plt.show()

dias = list(range(1, 10 + 1))
precios = [12.5, 13, 13.2, 12.8, 14, 15, 14.5, 16, 15.8, 17]

plt.figure(figsize=(7, 4))
plt.plot(dias, precios)
plt.title("Evolución del precio de un producto")
plt.xlabel("Dia")
plt.ylabel("Precio")
plt.grid(True)
plt.show()

categorias = ["Sueño", "Clases", "Ocio", "Deporte", "Estudio"]
horas = [56, 20, 25, 5, 14] 

plt.figure(figsize=(6, 6))
plt.pie(horas, labels=categorias, autopct="%1.1f%%")
plt.title("Distribución de un horario semanal")
plt.show()

random_values = np.random.uniform(0, 20, 100)

plt.figure(figsize=(7, 4))
plt.hist(random_values, bins=10, edgecolor='black')
plt.title("Histograma de nombres aleatorios")
plt.xlabel("Valor")
plt.ylabel("Freqüencia")
plt.show()