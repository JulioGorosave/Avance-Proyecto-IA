import os

print("1. Entrenar modelo")
print("2. Ejecutar interfaz")

option = input("Selecciona opción: ")

if option == "1":
    os.system("python model/train_model.py")

elif option == "2":
    os.system("python app/ui.py")