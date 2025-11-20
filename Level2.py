import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

datos = {
    "Alumno": [f"Alumno {i}" for i in range(1, 9)],
    "Matemáticas": [7, 5, 9, 6, 8, 4, 7, 9],
    "Lengua": [6, 7, 8, 5, 7, 6, 8, 9]
}

df_notas = pd.DataFrame(datos)
print(df_notas)

plt.figure(figsize=(8, 5))
plt.bar(df_notas["Alumno"], df_notas["Matemáticas"], label="Matemáticas")
plt.bar(df_notas["Alumno"], df_notas["Lengua"], bottom=df_notas["Matemáticas"], label="Lengua")
plt.title("Notas de los alumnos ")
plt.xlabel("Alumno")
plt.ylabel("Nota")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()

dias = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
temp_min = [10, 12, 11, 9, 10, 8, 7]
temp_max = [18, 20, 19, 21, 22, 20, 19]

plt.figure(figsize=(7, 4))
plt.plot(dias, temp_min, marker="o", label="Mínima")
plt.plot(dias, temp_max, marker="o", label="Máxima")
plt.title("Temperaturas mínimas y máximas de la semana")
plt.xlabel("Día")
plt.ylabel("Temperatura celcius")
plt.grid(True)
plt.legend()
plt.show()

altura = np.random.normal(165, 10, 20)
peso = np.random.normal(65, 12, 20)

plt.figure(figsize=(7, 4))
plt.scatter(altura, peso)
plt.title("Relación entre altura y peso")
plt.xlabel("Altura (cm)")
plt.ylabel("Peso (kg)")
plt.grid(True)
plt.show()

meses = ["Ene","Feb","Mar","Abr","May","Jun","Jul","Ago","Sep","Oct","Nov","Dic"]
ingresos = [2000, 2100, 1950, 2200, 2050, 2100, 2150, 2000, 2300, 2250, 2100, 2400]
gastos =   [1500, 1600, 1550, 1650, 1700, 1600, 1750, 1500, 1800, 1700, 1650, 1850]

x = np.arange(len(meses))

plt.figure(figsize=(9, 5))
plt.bar(x - 0.2, ingresos, width=0.4, label="Ingresos")
plt.bar(x + 0.2, gastos, width=0.4, label="Gastos")
plt.xticks(x, meses)
plt.title("Ingresos y gastos mensuales de una familia")
plt.xlabel("Mes")
plt.ylabel("Euros")
plt.legend()
plt.tight_layout()
plt.show()