import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("EjerUnit3/Ejers/notas.csv")

df["Media"] = df[["Matemáticas", "Catalán", "Inglés"]].mean(axis=1)

plt.figure(figsize=(8,5))
plt.bar(df["Nombre"], df["Media"], color='skyblue')
plt.title("Nota media de cada alumno")
plt.xlabel("Alumno")
plt.ylabel("Nota media")
plt.show()

respuestas = {
    "Me gusta Python": 45,
    "Prefiero JavaScript": 25,
    "Me es indiferente": 30
}

plt.figure(figsize=(6,6))
plt.pie(respuestas.values(), labels=respuestas.keys(), autopct="%1.1f%%", startangle=90, colors=["#66b3ff", "#99ff99", "#ffcc99"])
plt.title("Resultados de la encuesta de preferencias")
plt.show()

datos_ventas = {
    "Semana": [1, 2, 3, 4, 5],
    "Producto A": [150, 200, 250, 220, 300],
    "Producto B": [100, 120, 180, 160, 190],
    "Producto C": [80, 90, 100, 120, 140]
}
ventas = pd.DataFrame(datos_ventas)

plt.figure(figsize=(8,5))
plt.plot(ventas["Semana"], ventas["Producto A"], marker='o', label="Producto A")
plt.plot(ventas["Semana"], ventas["Producto B"], marker='o', label="Producto B")
plt.plot(ventas["Semana"], ventas["Producto C"], marker='o', label="Producto C")
plt.title("Ventas semanales de productos")
plt.xlabel("Semana")
plt.ylabel("Ventas")
plt.legend()
plt.grid(True)
plt.show()

plt.figure(figsize=(7,5))
sns.boxplot(data=df[["Matemáticas", "Catalán", "Inglés"]])
plt.title("Distribución de notas por asignatura")
plt.xlabel("Asignatura")
plt.ylabel("Nota")
plt.show()