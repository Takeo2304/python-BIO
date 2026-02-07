import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from skopt import gp_minimize
from skopt.space import Real

# Generar datos simulados de crecimiento de cannabis
def generar_datos(n=500):
    np.random.seed(42)
    temperatura = np.random.uniform(15, 35, n)
    humedad = np.random.uniform(40, 90, n)
    luz = np.random.uniform(200, 1000, n)
    fertilizante = np.random.uniform(0, 10, n)
    rendimiento = (temperatura * 0.3 + humedad * 0.2 + luz * 0.4 + fertilizante * 0.1) + np.random.normal(0, 5, n)
    df = pd.DataFrame({'Temperatura': temperatura, 'Humedad': humedad, 'Luz': luz, 'Fertilizante': fertilizante, 'Rendimiento': rendimiento})
    return df

df = generar_datos()

# Separar en características y etiquetas
X = df[['Temperatura', 'Humedad', 'Luz', 'Fertilizante']]
y = df['Rendimiento']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Modelo Random Forest
rf = RandomForestRegressor(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)

# Modelo Gradient Boosting
gb = GradientBoostingRegressor(n_estimators=100, learning_rate=0.1, random_state=42)
gb.fit(X_train, y_train)

# Modelo LSTM para series temporales
class LSTMModel(nn.Module):
    def __init__(self, input_size, hidden_size=50, num_layers=1):
        super(LSTMModel, self).__init__()
        self.lstm = nn.LSTM(input_size, hidden_size, num_layers, batch_first=True)
        self.fc = nn.Linear(hidden_size, 1)
    
    def forward(self, x):
        out, _ = self.lstm(x)
        out = self.fc(out[:, -1, :])
        return out

# Optimización Bayesiana para encontrar mejores condiciones
def funcion_objetivo(params):
    temp, hum, luz, fert = params
    prediccion = rf.predict([[temp, hum, luz, fert]])[0]
    return -prediccion  # Negativo porque queremos maximizar

search_space = [Real(15, 35, name='Temperatura'), Real(40, 90, name='Humedad'), Real(200, 1000, name='Luz'), Real(0, 10, name='Fertilizante')]
bayes_opt = gp_minimize(funcion_objetivo, search_space, n_calls=20, random_state=42)
mejores_condiciones = bayes_opt.x

# Generar alerta si no va a crecer
prediccion_rf = rf.predict([mejores_condiciones])[0]
if prediccion_rf < 10:
    print("⚠️ Alerta: Las condiciones no favorecen el crecimiento")
else:
    print("✅ Buenas condiciones para el crecimiento")

print(f"Mejores condiciones sugeridas: {mejores_condiciones}")

def cambiar_condiciones(temp, hum, luz, fert):
    prediccion = rf.predict([[temp, hum, luz, fert]])[0]
    if prediccion < 10:
        print("⚠️ Alerta: Condiciones desfavorables para el crecimiento")
    else:
        print("✅ Crecimiento óptimo")
    print(f"Predicción de rendimiento: {prediccion:.2f}")

# Ejemplo de uso: cambiar condiciones
cambiar_condiciones(30, 60, 800, 5)