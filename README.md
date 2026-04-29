#  Sistema Inteligente para el Cuidado de Plantas con IA

##  Descripción del proyecto

Este proyecto tiene como objetivo desarrollar un sistema inteligente capaz de monitorear las condiciones ambientales de plantas y generar recomendaciones de cuidado de forma automatizada utilizando inteligencia artificial.

El sistema analiza variables como la humedad del suelo, temperatura, humedad ambiental y luz solar, con el fin de ayudar a los usuarios a tomar decisiones adecuadas sobre el riego y mantenimiento de sus plantas.

---

##  Objetivo general

Diseñar e implementar un modelo de inteligencia artificial basado en Random Forest que permita predecir el nivel de riego necesario para una planta, a partir de datos ambientales.

---

##  Problemática

El cuidado de plantas puede ser complicado debido a factores como:

* Falta de conocimiento sobre necesidades específicas
* Errores comunes como exceso o falta de riego
* Dificultad para interpretar variables ambientales

Esto puede provocar el deterioro o muerte de las plantas.

---

##  Solución propuesta

Se propone un sistema que:

1. Recopila datos ambientales (simulados o mediante sensores)
2. Procesa la información
3. Genera recomendaciones automáticas como:

   * Regar la planta
   * No regar
   * Ajustar iluminación

---

##  Modelo de Inteligencia Artificial

Se utiliza el algoritmo **Random Forest**, debido a que:

* Reduce el sobreajuste (overfitting)
* Maneja múltiples variables simultáneamente
* Captura relaciones no lineales
* Ofrece buena precisión con bajo costo computacional

---

##  Dataset utilizado

* Nombre: *Irrigation Water Requirement Prediction Dataset*
* Fuente: Kaggle
* Link: https://www.kaggle.com/datasets/miadul/irrigation-water-requirement-prediction-dataset

### Variables utilizadas:

* Soil_Moisture
* Temperature_C
* Humidity
* Rainfall_mm
* Sunlight_Hours
* Soil_pH
* Soil_Type

### Variable objetivo:

* Irrigation_Need (Low, Medium, High)

---

##  Preprocesamiento de datos

Se aplican las siguientes técnicas:

* Eliminación o tratamiento de valores nulos
* Codificación de variables categóricas
* Normalización de datos
* Balanceo de clases (si es necesario)
* División en entrenamiento y prueba

---

##  Tecnologías utilizadas

* Python 3
* Scikit-learn
* Pandas
* NumPy

---

##  Funcionamiento del sistema

1. Se cargan los datos del dataset
2. Se preprocesan
3. Se entrena el modelo Random Forest
4. Se ingresan datos nuevos (simulados o reales)
5. El sistema genera una recomendación de riego

---

##  Estructura del proyecto

```
 proyecto-plantas-ia
│
├── main.py
├── model.py
├── data/
│   └── dataset.csv
├── utils/
│   └── preprocessing.py
├── interface/
│   └── ui.py
└── README.md
```

---

##  Futuras mejoras

* Integración con sensores reales (IoT)
* Aplicación web o móvil
* Uso de datos en tiempo real
* Mejora del modelo con datos reales
* Sistema de notificaciones

---

##  Autores

Proyecto desarrollado por:
* Angulo Martinez Angel Gabriel
* Gaynor Zurtia Cindy Geraldine
* Gorosave Osuna Julio Cesar

---

