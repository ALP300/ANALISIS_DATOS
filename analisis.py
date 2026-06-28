import pandas as pd
import matplotlib.pyplot as plt


datos = pd.read_csv("ATP.csv", low_memory=False)

finales = datos[datos['Round'] == 'The Final']

victorias_por_jugador = finales['Winner'].value_counts().head(15)

# Crear el gráfico
plt.figure(figsize=(12, 8))
# Usamos matplotlib en lugar de seaborn
plt.barh(victorias_por_jugador.index[::-1], victorias_por_jugador.values[::-1], color='skyblue')

# Añadir títulos y etiquetas
plt.title('Top 15 Jugadores con Más Torneos Ganados', fontsize=16)
plt.xlabel('Número de Torneos Ganados', fontsize=12)
plt.ylabel('Jugador (Ganador)', fontsize=12)

# Mostrar el gráfico
plt.tight_layout()
plt.show()