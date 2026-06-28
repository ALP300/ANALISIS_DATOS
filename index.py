import pandas as pd
import numpy as np

datos={
    'nombre': ['Ana', 'Luis', 'Maria', 'Carlos', np.nan, 'Raul', 'Sofia'],
    'edad': [25, 30, 22, np.nan, 35, 28, 32],
    'ciudad': ['Lima', 'Madrid', 'Barcelona', 'Bogota', 'Medellin', 'Bogota', 'Lima'],
    'salario': [25000, 30000, 22000, 28000, 35000, 28000, 22000]
}


df = pd.DataFrame(datos)
print(df.describe())
print(df.info())
print(df.columns)
print(df.values)
print(df.head())
print(df.tail())