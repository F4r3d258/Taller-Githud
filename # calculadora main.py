# calculadora.py
def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error: división entre cero"
    return a / b

print("Calculadora básica")
print("1. Suma  2. Resta  3. Multiplicación  4. División")
opcion = int(input("Elige una opción: "))
a = float(input("Número 1: "))
b = float(input("Número 2: "))

if opcion == 1:
    print("Resultado:", suma(a, b))
elif opcion == 2:
    print("Resultado:", resta(a, b))
elif opcion == 3:
    print("Resultado:", multiplicacion(a, b))
elif opcion == 4:
    print("Resultado:", division(a, b))
else:
    print("Opción inválida")