import pandas as pd 
import numpy as np
import seaborn as sns
# Manejo de tablas y organización de datos con pandas
df = pd.read_csv('https://raw.githubusercontent.com/LuisPerezTimana/Webinars/main/diabetes.csv')
df = df.loc[:, ["Glucose", "BMI", "Outcome"]] # Seleccionar columnas
df
# Selección de columnas relevantes
print("Columna BMI:\n", df.BMI)
# Filtrar datos
df_filtrado = df[df['BMI'] > 50]
print("Filtrado de datos (BMI > 50):\n", df_filtrado)
# Estadísticas descriptivas
print("Estadísticas descriptivas:\n", df.describe())
# Gráficos básicos con matplotlib
import matplotlib.pyplot as plt

# Filtrar datos por categoría según el valor de Outcome
# D: Diabético (Outcome = 1)
# C: Control (Outcome = 0)
D = df[df.Outcome == 1]
C = df[df.Outcome == 0]

# Crear un gráfico de dispersión
plt.figure(figsize=(8, 6))
plt.scatter(D.Glucose, D.BMI, label = "Diabético")
plt.scatter(C.Glucose, C.BMI, label = "Control")
plt.legend()
plt.xlabel('Glucose')
plt.ylabel('BMI')
plt.title('Relación Glucose-BMI')
plt.show()
# Separar en x e y
# x: todas las variables, menos la de salida
# y: variable de salida
x = df.iloc[:, :-1]
y = df.iloc[:,-1]
x
from sklearn.preprocessing import StandardScaler

# Estandarización de datos
scaler = StandardScaler()
x_scaled = scaler.fit_transform(x)
x_scaled
from sklearn.preprocessing import Normalizer

scaler = Normalizer()
x_scaled = scaler.fit_transform(x)
x_scaled
from sklearn.model_selection import train_test_split

# División de datos en conjuntos de entrenamiento y testeo
x_train, x_test, y_train, y_test = train_test_split(x_scaled, y, test_size=0.3, random_state = 42)
print("Tamaño del conjunto de entrenamiento:", x_train.shape)
print("Tamaño del conjunto de testeo:", x_test.shape)
from sklearn.ensemble import RandomForestClassifier
# Random Forest
rf = RandomForestClassifier()
rf.fit(x_train, y_train)
rf
from sklearn import tree
# Visualizamos el primer árbol del bosque aleatorio
plt.figure(figsize=(18, 10))
tree.plot_tree(rf.estimators_[0],
               filled = True);
plt.show()
x_test
y_pred_rf = rf.predict(x_test)
y_pred_rf
y_pred_proba_rf = rf.predict_proba(x_test)[:, 1]
y_pred_proba_rf
from sklearn.metrics import accuracy_score, roc_auc_score, roc_curve, confusion_matrix
# Calcular la exactitud del modelo
accuracy_rf = accuracy_score(y_test, y_pred_rf)

print("Exactitud del modelo de Random Forest:", round(accuracy_rf, 2))
# Curvas ROC
# La curva ROC mide el rendimiento del modelo en clasificación binaria
fpr_rf, tpr_rf, _ = roc_curve(y_test, y_pred_proba_rf)
roc_auc_rf = roc_auc_score(y_test, y_pred_proba_rf)

plt.figure(figsize=(10, 8))
plt.plot(fpr_rf, tpr_rf, label='Random Forest - AUC = ' + str(roc_auc_rf))
plt.plot([0, 1], [0, 1], 'k--')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('Tasa de Falsos Positivos')
plt.ylabel('Tasa de Verdaderos Positivos')
plt.title('Curva ROC')
plt.legend(loc="lower right")
plt.show()
# Matrices de confusión
conf_matrix_rf = confusion_matrix(y_test, y_pred_rf)

plt.figure(figsize = (10, 5))
sns.heatmap(conf_matrix_rf, annot=True, fmt='d', cmap='Blues')
plt.xlabel('Predicción')
plt.ylabel('Actual')
plt.title('Matriz de Confusión - Random Forest')
# Visualización de la predicción en el espacio de características
x_min, x_max = x.Glucose.min() - 1, x.Glucose.max() + 1
y_min, y_max = x.BMI.min() - 1, x.BMI.max() + 1
xx, yy = np.meshgrid(np.arange(x_min, x_max, 1), np.arange(y_min, y_max, 1))
matriz = scaler.fit_transform(np.c_[xx.ravel(), yy.ravel()])
Z = rf.predict(matriz)
Z = Z.reshape(xx.shape)

plt.figure(figsize=(10, 6))
plt.contourf(xx, yy, Z, alpha=0.3, cmap='viridis')
plt.scatter(D.Glucose, D.BMI, label = "Diabético")
plt.scatter(C.Glucose, C.BMI, label = "Control")
plt.legend()
plt.title('Predicción con Random Forest')
plt.xlabel('Glucose')
plt.ylabel('BMI')
plt.show()