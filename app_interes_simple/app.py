
def interes_simple():
    print("=== Calculadora de Interés Simple ===")
    print("Opciones: ")
    print("1. Calcular Capital (C)")
    print("2. Calcular Tasa de interés (T)")
    print("3. Calcular Interés (I)")
    print("4. Calcular Monto Final (R)")
    print("5. Calcular Tiempo (t)")
    
    opcion = int(input("Seleccione una opción (1-5): "))

    # Selección de unidad de tiempo
    print("\nSeleccione unidad de tiempo:")
    print("1. Años")
    print("2. Meses")
    print("3. Días")
    unidad = int(input("Ingrese opción (1-3): "))

    # Conversión de tiempo
    def convertir_tiempo(t, unidad):
        if unidad == 1:  # años
            return t
        elif unidad == 2:  # meses
            return t / 12
        elif unidad == 3:  # días
            return t / 360
        else:
            return t

    if opcion == 1:  # Calcular C
        I = float(input("Ingrese el Interés (I): "))
        T = float(input("Ingrese la Tasa % (T): "))
        t = float(input("Ingrese el Tiempo: "))
        t = convertir_tiempo(t, unidad)
        C = (I * 100) / (T * t)
        print(f"\nEl Capital (C) es: {C:.2f}")

    elif opcion == 2:  # Calcular T
        I = float(input("Ingrese el Interés (I): "))
        C = float(input("Ingrese el Capital (C): "))
        t = float(input("Ingrese el Tiempo: "))
        t = convertir_tiempo(t, unidad)
        T = (I * 100) / (C * t)
        print(f"\nLa Tasa de interés (T) es: {T:.2f}%")

    elif opcion == 3:  # Calcular I
        C = float(input("Ingrese el Capital (C): "))
        T = float(input("Ingrese la Tasa % (T): "))
        t = float(input("Ingrese el Tiempo: "))
        t = convertir_tiempo(t, unidad)
        I = (C * T * t) / 100
        print(f"\nEl Interés (I) es: {I:.2f}")

    elif opcion == 4:  # Calcular R
        C = float(input("Ingrese el Capital (C): "))
        T = float(input("Ingrese la Tasa % (T): "))
        t = float(input("Ingrese el Tiempo: "))
        t = convertir_tiempo(t, unidad)
        I = (C * T * t) / 100
        R = C + I
        print(f"\nEl Monto Final (R) es: {R:.2f}")

    elif opcion == 5:  # Calcular t
        I = float(input("Ingrese el Interés (I): "))
        C = float(input("Ingrese el Capital (C): "))
        T = float(input("Ingrese la Tasa % (T): "))
        t = (I * 100) / (C * T)

        if unidad == 2:  # convertir a meses
            t = t * 12
            print(f"\nEl Tiempo (t) es: {t:.2f} meses")
        elif unidad == 3:  # convertir a días
            t = t * 360
            print(f"\nEl Tiempo (t) es: {t:.2f} días")
        else:
            print(f"\nEl Tiempo (t) es: {t:.2f} años")

    else:
        print("❌ Opción no válida.")

# Ejecutar la aplicación
if __name__ == "__main__":
    interes_simple()
