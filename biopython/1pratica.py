import torch
import torch.nn as nn
import torch.optim as optim
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from mi_red_neuronal import DiabetesNN

# Descargar y cargar los datos desde la URL
url = "https://raw.githubusercontent.com/LuisPerezTimana/Webinars/main/diabetes.csv"
datos = pd.read_csv(url)

# Seleccionar características para escalar (supongamos que son las primeras columnas excepto la última)
X = datos.iloc[:, :-1].values  # Ajusta según las columnas que usaste para entrenar tu modelo

# Ajustar el escalador con los datos originales
scaler = StandardScaler()
scaler.fit(X)  # Ahora scaler está ajustado

# Guardar el escalador (opcional si lo quieres reutilizar)
import joblib
joblib.dump(scaler, "scaler.pkl")

# Cargar el modelo guardado
model = DiabetesNN()  # Reconstruir la arquitectura
model.load_state_dict(torch.load("C:/Users/Acer/Desktop/python/biopython/modelo_diabetes.pth"))
model.eval()  # Poner el modelo en modo de evaluación

# Nuevos datos para predicción
nuevos_datos = np.array([
    [35, 66, 29, 120, 25.3, 0.627, 33, 0],  # Caso 1
    [120, 85, 45, 145, 30.2, 0.678, 40, 1]  # Caso 2
])

# Escalar los nuevos datos
nuevos_datos_escalados = scaler.transform(nuevos_datos)

# Convertir los datos escalados a tensores de PyTorch
nuevos_datos_tensor = torch.tensor(nuevos_datos_escalados, dtype=torch.float32)

# Hacer predicciones
with torch.no_grad():
    predicciones = model(nuevos_datos_tensor).squeeze()
    predicciones_clases = (predicciones > 0.5).float()  # Convertir probabilidades a clases

# Imprimir resultados
for i, prediccion in enumerate(predicciones_clases):
    print(f"Caso {i+1}: {'Diabético' if prediccion.item() == 1 else 'No Diabético'}")