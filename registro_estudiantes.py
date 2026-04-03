estudiantes = []

def registro(alumno):
    alumno["Nombre"] = str(input("Ingresar nombre del estudiante: "))
    if alumno["Nombre"].strip().lower() == "salir":
        return False
    alumno["Edad"] = int(input("Ingresar edad del estudiante: "))
    for i in range(3):
        nota = float(input(f"Ingresar nota {i + 1}: "))
        alumno["Notas"].append(nota)
    return True

def promedio(alumno):
    return sum(alumno["Notas"]) / len(alumno["Notas"])

def mejor_promedio():
    if not estudiantes:
        print("No hay estudiantes registrados.")
        return
    mejor_alumno = max(estudiantes, key=lambda a: promedio(a))
    print(f"\nEl estudiante con mejor promedio es: {mejor_alumno['Nombre']} con {promedio(mejor_alumno):.2f}")

# Registro de estudiantes
print("=== Sistema de Registro de Estudiantes ===")
print("Escribí 'Salir' como nombre para terminar.\n")

while True:
    alumno = {"Nombre": None, "Edad": None, "Notas": []}
    continuar = registro(alumno)
    if not continuar:
        break
    estudiantes.append(alumno)
    print(f"Estudiante '{alumno['Nombre']}' registrado exitosamente.\n")

# Mostrar resultados
if estudiantes:
    print("\n=== Resultados ===")
    for alumno in estudiantes:
        print(f"{alumno['Nombre']} - Promedio: {promedio(alumno):.2f}")
    mejor_promedio()
