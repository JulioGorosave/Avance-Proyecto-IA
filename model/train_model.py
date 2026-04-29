import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

# ==============================
# RUTAS DINÁMICAS 
# ==============================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(BASE_DIR, 'data', 'irrigation_prediction.csv')
model_path = os.path.join(BASE_DIR, 'model', 'model.pkl')

# ===============
# CARGAR DATASET
# ===============
data = pd.read_csv(data_path)

print("Columnas del dataset:")
print(data.columns)
print("\nPrimeras filas:")
print(data.head())

# Validación básica
if data.empty:
    raise ValueError("El dataset está vacío")

# =================
#SEPARAR VARIABLES
# =================
# Columna objetivo correcta
TARGET = 'Irrigation_Need'

if TARGET not in data.columns:
    raise ValueError(f"La columna '{TARGET}' no existe en el dataset")

y = data[TARGET]
X = data.drop(TARGET, axis=1)

# ======================
# CONVERTIR CATEGÓRICAS
# ======================
X = pd.get_dummies(X)

print("\nColumnas después de encoding:")
print(X.columns)

# ==================
# DIVISIÓN DE DATOS
# ==================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# =====================
# MODELO RANDOM FOREST
# =====================
model = RandomForestClassifier(n_estimators=100, random_state=42)

print("\nEntrenando modelo...")
model.fit(X_train, y_train)

# ===================
# EVALUACIÓN BÁSICA
# ===================
accuracy = model.score(X_test, y_test)
print(f"Precisión del modelo: {accuracy:.2f}")

# ==============================
# GUARDAR MODELO Y COLUMNAS
# ==============================
# Guardamos también las columnas para evitar errores en la UI
model_data = {
    "model": model,
    "columns": X.columns.tolist()
}

with open(model_path, 'wb') as f:
    pickle.dump(model_data, f)

print("\n✅ Modelo guardado correctamente en:", model_path)

#########PARA VER EL SOBRE-ENTRENAMIENTO##############
from sklearn.metrics import classification_report

y_pred = model.predict(X_test)

print("\nReporte de clasificación:")
print(classification_report(y_test, y_pred))