# ------------------------------------------------------------
# Programa: Clasificación de compromiso de sesiones (Dinámico)
# Curso: Fundamentos de Programación - Fase 5
# Problema 1 del banco de problemas V2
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
    print("\n" + "=" * 55)  # Imprime una línea decorativa con salto de línea.
    print("       INFORME DE COMPROMISO DE SESIONES")  # Imprime el título del informe.
    print("=" * 55)  # Imprime otra línea decorativa.
    
    for sesion in sesiones:  # Recorre cada fila de la matriz dinámica.
        id_cliente = sesion[0]  # Extrae el ID del cliente de la posición 0.
        duracion = sesion[1]  # Extrae la duración de la posición 1.
        clics = sesion[2]  # Extrae el número de clics de la posición 2.
        
        clasificacion = clasificar_compromiso(duracion, clics)  # Llama a la función de clasificación.
        
        # Muestra el resultado formateado en columnas
        print(f"ID del cliente: {id_cliente:<10} | Clasificación: {clasificacion}") 

def main():  # Define la función principal.
    sesiones = []  # Crea una matriz (lista) vacía para almacenar los datos ingresados.
    print("--- REGISTRO DE SESIONES DE CLIENTES ---")  # Muestra mensaje de bienvenida.
    
    # Validación para exigir mínimo 5 sesiones usando un ciclo while
    cantidad_sesiones = 0  # Inicializa una variable contadora en cero.
    while cantidad_sesiones < 5:  # Mientras la cantidad sea menor a 5, el ciclo se repite.
        try:  # Bloque try para manejar errores si el usuario escribe letras en vez de números.
            cantidad_sesiones = int(input("¿Cuántas sesiones desea registrar? (Mínimo 5): "))  # Pide la cantidad.
            if cantidad_sesiones < 5:  # Si el usuario ingresa menos de 5...
                print("❌ Error: Debe ingresar al menos 5 sesiones según las instrucciones.\n")  # ...muestra error y repite.
        except ValueError:  # Si el usuario escribe algo que no es un número entero...
            print("❌ Error: Por favor ingrese un número entero válido.\n")  # ...muestra mensaje de error.

    # Ciclo for para pedir los datos de cada sesión, según la cantidad elegida
    for i in range(cantidad_sesiones):  # Se repetirá 'cantidad_sesiones' veces.
        print(f"\n--- Datos de la sesión {i + 1} ---")  # Indica qué número de sesión se está registrando.
        
        id_cliente = input("Ingrese el ID del cliente (Ej. CL001): ")  # Pide el ID (se guarda como texto).
        
        # Validación para asegurar que la duración sea un número
        while True:  # Ciclo infinito que se rompe con un break si el dato es correcto.
            try:
                duracion = int(input("Ingrese la duración de la sesión (en segundos): "))  # Pide la duración.
                break  # Si es un número válido, rompe el ciclo.
            except ValueError:
                print("❌ Error: La duración debe ser un número entero.")

        # Validación para asegurar que los clics sean un número
        while True:
            try:
                clics = int(input("Ingrese el número de clics: "))  # Pide los clics.
                break  # Si es un número válido, rompe el ciclo.
            except ValueError:
                print("❌ Error: Los clics deben ser un número entero.")

        # Agrega la nueva sesión (como una sub-lista) a la matriz principal
        sesiones.append([id_cliente, duracion, clics])  # El método append agrega elementos al final de la lista.

    # Una vez terminado el registro, llama a la función para mostrar los resultados
    generar_informe(sesiones)  # Pasa la matriz llena como argumento.

if __name__ == "__main__":  # Verifica si el archivo se ejecuta directamente.
    main()  # Ejecuta la función principal.