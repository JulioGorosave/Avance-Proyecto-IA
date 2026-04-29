import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tkinter as tk
import pickle
import pandas as pd
from sensors.sensor_simulator import get_sensor_data

# Cargar modelo
with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)

# Función de predicción
def predict():
    sensor_data = get_sensor_data()
    
    # Convertir a DataFrame
    df = pd.DataFrame([sensor_data])

    # One-hot encoding
    df = pd.get_dummies(df)

    # Asegurar mismas columnas del entrenamiento
    model_columns = model.feature_names_in_
    df = df.reindex(columns=model_columns, fill_value=0)

    prediction = model.predict(df)[0]

    result_label.config(
        text=f"Datos sensores:\n{sensor_data}\n\nRecomendación: {prediction}"
    )

# UI
root = tk.Tk()
root.title("Sistema Inteligente de Cuidado de Plantas")

btn = tk.Button(root, text="Obtener datos y predecir", command=predict)
btn.pack(pady=20)

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()