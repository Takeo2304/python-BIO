import torch
import torch.nn as nn
import torch.optim as optim
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Cargar los datos
url = "https://raw.githubusercontent.com/LuisPerezTimana/Webinars/main/diabetes.csv"
df = pd.read_csv(url)  # Cargar el archivo CSV

# Seleccionar solo las columnas necesarias
df = df.loc[:, ["Glucose", "BMI", "Outcome"]]  # Seleccionar columnas relevantes

# Selección de características y salida
X = df.drop(columns=["Outcome"])  # Variables de entrada (todas excepto "Outcome")
y = df["Outcome"]                 # Variable de salida (clasificación binaria)

# Dividir los datos en conjuntos de entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Estandarizar las características
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Convertir los datos a tensores de PyTorch
X_train_tensor = torch.tensor(X_train, dtype=torch.float32)
y_train_tensor = torch.tensor(y_train.values, dtype=torch.float32)
X_test_tensor = torch.tensor(X_test, dtype=torch.float32)
y_test_tensor = torch.tensor(y_test.values, dtype=torch.float32)

# Definir el modelo , su estrurctura
class DiabetesNN(nn.Module):
    def __init__(self):
        super(DiabetesNN, self).__init__()
        self.fc1 = nn.Linear(X_train.shape[1], 16)  # Capa oculta con 16 neuronas
        self.relu = nn.ReLU()                      # Activación ReLU
        self.fc2 = nn.Linear(16, 1)                # Capa de salida (1 neurona)
    
    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)
        return torch.sigmoid(x)

# Inicializar el modelo, la función de pérdida y el optimizador
model = DiabetesNN()
criterion = nn.BCELoss()  # Pérdida para clasificación binaria
optimizer = optim.Adam(model.parameters(), lr=0.001) #obtiene pesos y sesgos de la red / ir= tasa de aprendizaje

# Entrenamiento del modelo
epochs = 100
for epoch in range(epochs):
    model.train()  # Modo de entrenamiento
    optimizer.zero_grad()  # Limpiar gradientes previos
    
    # predicciones
    outputs = model(X_train_tensor).squeeze() #elimina dimesiones extra
    loss = criterion(outputs, y_train_tensor) #compara las predicciones con el va real
    
    # actualiza los pesos
    loss.backward()  #calcula los grandientes de peso 
    optimizer.step()
    
    if (epoch + 1) % 10 == 0:   #peermite ver si el modelo esta mejorando 
        print(f"Época {epoch+1}/{epochs}, Pérdida: {loss.item()}")

# Evaluación del modelo
model.eval()
with torch.no_grad():
    predictions = model(X_test_tensor).squeeze()
    predictions = (predictions > 0.5).float()  # Convertir probabilidades a clases si la prob > 0.5 (1) bdiabets 
    accuracy = (predictions == y_test_tensor).sum() / y_test_tensor.size(0) # cuantas predicciones coinciden con los relaes 
    print(f"Precisión en el conjunto de prueba: {accuracy.item() * 100:.2f}%")
    #torch.save(model.state_dict(), "modelo_diabetes.pth")


