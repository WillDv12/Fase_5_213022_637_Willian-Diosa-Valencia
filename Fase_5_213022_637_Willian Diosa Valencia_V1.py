# ------------------------------------------------------------
# Programa: Clasificación de compromiso de sesiones
# Curso: Fundamentos de Programación - Fase 5
# Problema 1 del banco de problemas V1
# Estudiante: Willian Diosa Valencia
# Grupo: 213022_637
# ------------------------------------------------------------

def clasificar_compromiso(duracion, clics):  # Define la función que recibe duración y clics.
    if duracion > 180 and clics > 8:  # Verifica si cumple la condición para "Alto".
        return "Alto"  # Devuelve la clasificación "Alto".
    elif duracion < 60 or clics < 3:  # Verifica si cumple la condición para "Bajo".
        return "Bajo"  # Devuelve la clasificación "Bajo".
    else:  # Si no se cumplió ninguna condición anterior.
        return "Medio"  # Devuelve la clasificación "Medio".

def generar_informe(sesiones):  # Define la función que genera el informe.
    print("Informe de compromiso de sesiones")  # Imprime el título del informe.
    print("-" * 55)  # Imprime una línea separadora.
    for sesion in sesiones:  # Recorre cada fila de la matriz.
        id_cliente = sesion[0]  # Extrae el ID del cliente.
        duracion = sesion[1]  # Extrae la duración de la sesión.
        clics = sesion[2]  # Extrae el número de clics.
        clasificacion = clasificar_compromiso(duracion, clics)  # Llama a la función de clasificación.
        print(f"ID del cliente: {id_cliente} | Clasificación: {clasificacion}")  # Muestra el resultado.

def main():  # Define la función principal.
    sesiones = [  # Crea la matriz con al menos 5 sesiones.
        ["CL001", 200, 10],  # Sesión 1: duración 200, clics 10.
        ["CL002", 45, 5],  # Sesión 2: duración 45, clics 5.
        ["CL003", 120, 2],  # Sesión 3: duración 120, clics 2.
        ["CL004", 120, 6],  # Sesión 4: duración 120, clics 6.
        ["CL005", 181, 9],  # Sesión 5: duración 181, clics 9.
        ["CL006", 60, 3],  # Sesión 6: duración 60, clics 3.
    ]  # Cierra la matriz.
    generar_informe(sesiones)  # Llama a la función que muestra el informe.

if __name__ == "__main__":  # Verifica si el archivo se ejecuta directamente.
    main()  # Ejecuta la función principal.