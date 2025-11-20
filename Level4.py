import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

np.random.seed(0)
dias = np.arange(1, 31)
minutos = np.random.randint(20, 120, size=30)
deporte = pd.DataFrame({"Día": dias, "Minutos": minutos})

plt.figure(figsize=(7,4))
plt.hist(deporte["Minutos"], bins=10, color="skyblue", edgecolor="black")
plt.title("Distribución de minutos de ejercicio (30 días)")
plt.xlabel("Minutos de ejercicio")
plt.ylabel("Frecuencia")
plt.show()

plt.figure(figsize=(8,4))
plt.plot(deporte["Día"], deporte["Minutos"], marker='o', color="green")
plt.title("Evolución de los minutos de ejercicio")
plt.xlabel("Día")
plt.ylabel("Minutos")
plt.grid(True)
plt.show()

meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
ingresos = [2000, 2100, 1900, 2300, 2200, 2100, 2000, 2050, 2100, 2150, 2250, 2300]
gastos = [1500, 1600, 1550, 1700, 1800, 1750, 1600, 1650, 1700, 1800, 1850, 1900]

presupuesto = pd.DataFrame({
    "Mes": meses,
    "Ingresos": ingresos,
    "Gastos": gastos
})
presupuesto["Ahorro"] = presupuesto["Ingresos"] - presupuesto["Gastos"]
presupuesto["Ahorro acumulado"] = presupuesto["Ahorro"].cumsum()

plt.figure(figsize=(8,5))
plt.bar(presupuesto["Mes"], presupuesto["Ingresos"], label="Ingresos", color="lightgreen")
plt.bar(presupuesto["Mes"], presupuesto["Gastos"], bottom=presupuesto["Ingresos"], label="Gastos", color="salmon")
plt.title("Comparación de ingresos y gastos mensuales")
plt.xlabel("Mes")
plt.ylabel("Cantidad euros")
plt.legend()
plt.show()

plt.figure(figsize=(8,4))
plt.plot(presupuesto["Mes"], presupuesto["Ahorro acumulado"], marker='o', color="blue")
plt.title("Evolución del ahorro acumulado")
plt.xlabel("Mes")
plt.ylabel("Ahorro acumulado")
plt.grid(True)
plt.show()

temp_min = [3, 5, 7, 9, 12, 16, 19, 18, 15, 11, 7, 4]
temp_max = [12, 14, 16, 19, 23, 27, 30, 29, 25, 20, 15, 12]

clima = pd.DataFrame({
    "Mes": meses,
    "Temp mínima": temp_min,
    "Temp máxima": temp_max
})
clima["Temp media"] = (clima["Temp mínima"] + clima["Temp máxima"]) / 2

plt.figure(figsize=(8,4))
plt.plot(clima["Mes"], clima["Temp mínima"], marker='o', color="blue", label="Temperatura mínima")
plt.plot(clima["Mes"], clima["Temp máxima"], marker='o', color="red", label="Temperatura máxima")
plt.title("Temperaturas mínimas y máximas anuales")
plt.xlabel("Mes")
plt.ylabel("Temperatura celcius")
plt.legend()
plt.grid(True)
plt.show()

plt.figure(figsize=(8,4))
sns.barplot(x="Mes", y="Temp media", data=clima, palette="coolwarm")
plt.title("Temperatura media por mes")
plt.xlabel("Mes")
plt.ylabel("Temperatura media celcius")
plt.show()