import streamlit as st
import torch
import torch.nn as nn
import numpy as np

# Definir la arquitectura del modelo
class DiabetesNN(nn.Module):
    def __init__(self):
        super(DiabetesNN, self).__init__()
        self.fc1 = nn.Linear(8, 16)  # Capa oculta con 16 neuronas
        self.relu = nn.ReLU()        # Activación ReLU
        self.fc2 = nn.Linear(16, 1)  # Capa de salida (1 neurona)
    
    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)
        return torch.sigmoid(x)

# Cargar el modelo y los pesos
model = DiabetesNN()
model.load_state_dict(torch.load("C:/Users/Acer/Desktop/python/biopython/modelo_diabetes.pth"))
model.eval()

# Configurar la aplicación en Streamlit
st.title("Predicción de Diabetes con Redes Neuronales")
st.subheader("Introduce los datos del paciente para obtener una predicción:")

# Entradas del usuario
glucosa = st.number_input("Nivel de Glucosa", min_value=0, max_value=300, value=100)
bmi = st.number_input("Índice de Masa Corporal (BMI)", min_value=0.0, max_value=50.0, value=25.0)
presion_arterial = st.number_input("Presión Arterial", min_value=0, max_value=200, value=70)
edad = st.number_input("Edad", min_value=0, max_value=120, value=30)
insulina = st.number_input("Nivel de Insulina", min_value=0, max_value=900, value=50)
resistencia = st.number_input("Resistencia a la Insulina", min_value=0.0, max_value=10.0, value=0.5)
actividad_fisica = st.number_input("Nivel de Actividad Física (0-10)", min_value=0, max_value=10, value=5)
embarazos = st.number_input("Número de Embarazos", min_value=0, max_value=20, value=1)

# Botón para realizar la predicción
if st.button("Predecir"):
    # Crear el tensor de entrada
    input_data = torch.tensor(
        [
            [
                glucosa,
                bmi,
                presion_arterial,
                edad,
                insulina,
                resistencia,
                actividad_fisica,
                embarazos,
            ]
        ],
        dtype=torch.float32,
    )

    # Realizar la predicción
    with torch.no_grad():
        prediction = model(input_data).item()
        resultado = "Positivo para diabetes" if prediction > 0.5 else "Negativo para diabetes"

    # Mostrar el resultado
    st.subheader("Resultado de la predicción:")
    st.write(f"Probabilidad de diabetes: {prediction * 100:.2f}%")
    st.write(f"Diagnóstico: {resultado}")

