# Programa: Calculadora de Promedios Escolares
# Autor: Rubi Descalzi Tenorio
# Curso: Sintaxis de Python
# Descripción: Programa que permite ingresar materias y calificaciones,
# calcular promedio, determinar aprobados/reprobados y mostrar estadísticas.

def ingresar_calificaciones():
    """
    Permite ingresar materias y sus calificaciones.
    Retorna dos listas: materias y calificaciones.
    """

    materias = []
    calificaciones = []

    print("\n--- INGRESO DE MATERIAS ---")

    while True:

        materia = input("Ingrese el nombre de la materia: ").strip()

        if not materia:
            print("⚠ Error: El nombre de la materia no puede estar vacío.")
            continue

        # Validación de la calificación
        while True:
            try:
                nota = float(input("Ingrese la calificación (0 - 10): "))

                if 0 <= nota <= 10:
                    break
                else:
                    print("⚠ La calificación debe estar entre 0 y 10.")

            except ValueError:
                print("⚠ Debe ingresar un número válido.")

        materias.append(materia)
        calificaciones.append(nota)

        # Confirmar si desea continuar
        while True:
            continuar = input("¿Desea agregar otra materia? (s/n): ").lower()

            if continuar in ["s", "n"]:
                break
            else:
                print("⚠ Ingrese 's' para sí o 'n' para no.")

        if continuar == "n":
            break

    return materias, calificaciones


def calcular_promedio(calificaciones):
    """
    Calcula el promedio general.
    """

    if not calificaciones:
        return 0

    return sum(calificaciones) / len(calificaciones)


def determinar_estado(calificaciones, umbral=5.0):
    """
    Determina qué materias están aprobadas o reprobadas.
    Retorna listas de índices.
    """

    aprobadas = []
    reprobadas = []

    for i in range(len(calificaciones)):

        if calificaciones[i] >= umbral:
            aprobadas.append(i)
        else:
            reprobadas.append(i)

    return aprobadas, reprobadas


def encontrar_extremos(calificaciones):
    """
    Encuentra los índices de la nota más alta y más baja.
    """

    if not calificaciones:
        return None, None

    indice_max = 0
    indice_min = 0

    for i in range(1, len(calificaciones)):

        if calificaciones[i] > calificaciones[indice_max]:
            indice_max = i

        if calificaciones[i] < calificaciones[indice_min]:
            indice_min = i

    return indice_max, indice_min


def mostrar_resumen(materias, calificaciones, promedio, aprobadas, reprobadas, indice_max, indice_min):
    """
    Muestra todos los resultados de forma organizada.
    """

    print("\n===============================")
    print("      RESUMEN DE RESULTADOS")
    print("===============================\n")

    print("{:<5} {:<20} {:<10}".format("No", "Materia", "Nota"))
    print("-" * 40)

    for i in range(len(materias)):
        print("{:<5} {:<20} {:<10}".format(i+1, materias[i], calificaciones[i]))

    print("\nPromedio general:", round(promedio, 2))

    print("\nMaterias APROBADAS:")
    if aprobadas:
        for i in aprobadas:
            print(f"✔ {materias[i]} ({calificaciones[i]})")
    else:
        print("Ninguna")

    print("\nMaterias REPROBADAS:")
    if reprobadas:
        for i in reprobadas:
            print(f"✘ {materias[i]} ({calificaciones[i]})")
    else:
        print("Ninguna")

    if indice_max is not None:
        print(f"\n🏆 Mejor calificación: {materias[indice_max]} ({calificaciones[indice_max]})")

    if indice_min is not None:
        print(f"📉 Peor calificación: {materias[indice_min]} ({calificaciones[indice_min]})")

    print("\n===============================")


def main():

    print("===================================")
    print("   SISTEMA DE PROMEDIOS ESCOLARES")
    print("===================================")

    materias, calificaciones = ingresar_calificaciones()

    if not materias:
        print("\nNo se ingresaron materias.")
        print("Programa finalizado.")
        return

    promedio = calcular_promedio(calificaciones)

    aprobadas, reprobadas = determinar_estado(calificaciones)

    indice_max, indice_min = encontrar_extremos(calificaciones)

    mostrar_resumen(
        materias,
        calificaciones,
        promedio,
        aprobadas,
        reprobadas,
        indice_max,
        indice_min
    )

    print("\nGracias por utilizar el programa.")
    print("Hasta luego 👋")


if __name__ == "__main__":
    main()