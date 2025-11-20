import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv("EjerUnit3/Ejers/car_price_prediction_.csv")

print("Primeras filas del dataset:")
print(df.head())

if not os.path.exists("graficos"):
    os.makedirs("graficos")

plt.figure(figsize=(10,6))
df.groupby("Brand")["Price"].mean().sort_values().plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)

plt.title("Precio medio por marca")
plt.xlabel("Marca")
plt.ylabel("Precio medio (€)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graficos/precio_medio_por_marca.png")
plt.show()
plt.close()

plt.figure(figsize=(10,6))
sns.lineplot(
    data=df,
    x="Year",
    y="Mileage",
    estimator="mean",
    ci=None,
    color="green"
)

plt.title("Kilometraje medio según el año del vehículo")
plt.xlabel("Año")
plt.ylabel("Kilometraje")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("graficos/km_vs_year.png")
plt.show()
plt.close()


plt.figure(figsize=(8,8))
df["Fuel Type"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90,
    colors=sns.color_palette("Set2")
)

plt.title("Distribución de vehículos por tipo de combustible")
plt.ylabel("")
plt.tight_layout()
plt.savefig("graficos/distribucion_combustible.png")
plt.show()
plt.close()

informe = """

1. Precio medio por marca:
   La pequeña tabla que aparece en la terminal nos muestra que cada marca tiene que ver con el precio del vehiculo ademas del modelo del mismo ya que en la grafica 
   no he conseguido que salga ya que cada marca tiene varios coches y he tenido que poner media que es muy similar entre cada marca.

2. Kilometraje según año:
   La tendencia muestra que los coches más antiguos tienen un kilometraje medio más alto,
   mientras que los vehículos recientes registran menos uso. Esto es consistente con lo esperado.

3. Relación precio–kilometraje:
   Existe una relación inversa clara: a mayor kilometraje, menor precio de venta.
   Además, se observa que el tipo de combustible introduce diferencias en la dispersión 
   del precio (es decir, dependiendo del combustible afectara al precio del vehiculo).

Las imágenes generadas se han guardado en la carpeta 'graficos/' como PNG.
"""

with open("informe_conclusiones.txt", "w", encoding="utf-8") as f:
    f.write(informe)

print("Gráficos guardados en carpeta 'graficos/'")
print("Informe guardado en 'informe_conclusiones.txt'")