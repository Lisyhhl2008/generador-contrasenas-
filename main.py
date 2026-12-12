import secrets
import string
from functools import reduce

# ==============================================================================
# PROYECTO INTEGRADOR: GENERADOR Y EVALUADOR DE CONTRASEÑAS SEGURAS
# Integra: Estructuras condicionales, repetitivas y programación funcional.
# ==============================================================================

def obtener_conjunto_caracteres(usar_mayus, usar_minus, usar_nums, usar_simbolos):
    """Construye el conjunto de caracteres permitidos según la elección del usuario."""
    caracteres = ""
    if usar_mayus:
        caracteres += string.ascii_uppercase
    if usar_minus:
        caracteres += string.ascii_lowercase
    if usar_nums:
        caracteres += string.digits
    if usar_simbolos:
        caracteres += "!@#$%^&*()-_=+[]{}|;:,.<>?"
    return caracteres


def generar_contrasena(longitud, caracteres):
    """Genera una contraseña criptográficamente segura usando comprensión de listas."""
    return "".join(secrets.choice(caracteres) for _ in range(longitud))


def evaluar_fortaleza(contrasena):
    """
    Evalúa la seguridad de una contraseña aplicando técnicas de programación
    funcional (funciones lambda, map y reduce).
    """
    criterios = [
        lambda c: len(c) >= 12,
        lambda c: any(ch.isupper() for ch in c),
        lambda c: any(ch.islower() for ch in c),
        lambda c: any(ch.isdigit() for ch in c),
        lambda c: any(ch in "!@#$%^&*()-_=+[]{}|;:,.<>?" for ch in c),
    ]

    resultados = list(map(lambda regla: 1 if regla(contrasena) else 0, criterios))
    puntaje = reduce(lambda acc, val: acc + val, resultados, 0)

    if puntaje == 5:
        return "Muy Fuerte (5/5)"
    elif puntaje >= 3:
        return "Media (3-4/5)"
    else:
        return "Débil (0-2/5)"


def pedir_si_no(mensaje):
    """Estructura repetitiva para validar entradas de tipo sí/no."""
    while True:
        respuesta = input(f"{mensaje} (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta == "s"
        print("Entrada no válida. Por favor responde 's' o 'n'.")


def mostrar_menu():
    print("\n=== GENERADOR Y EVALUADOR DE CONTRASEÑAS SEGURAS ===")
    print("1. Generar una contraseña personalizada")
    print("2. Generar un lote de contraseñas y filtrar las 'Muy Fuertes'")
    print("3. Evaluar una contraseña existente")
    print("4. Salir")


def main():
    historial = []

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-4): ").strip()

        if opcion == "1":
            try:
                longitud = int(input("Ingresa la longitud deseada (mínimo 8): "))
                if longitud < 8:
                    print("La longitud mínima recomendada es 8 caracteres.")
                    continue
            except ValueError:
                print("Error: Debes ingresar un número entero.")
                continue

            usar_mayus = pedir_si_no("¿Incluir mayúsculas?")
            usar_minus = pedir_si_no("¿Incluir minúsculas?")
            usar_nums = pedir_si_no("¿Incluir números?")
            usar_simbolos = pedir_si_no("¿Incluir símbolos?")

            caracteres = obtener_conjunto_caracteres(usar_mayus, usar_minus, usar_nums, usar_simbolos)
            if not caracteres:
                print("Error: Debes seleccionar al menos un tipo de carácter.")
                continue

            clave = generar_contrasena(longitud, caracteres)
            nivel = evaluar_fortaleza(clave)
            historial.append((clave, nivel))

            print(f"\nContraseña generada: {clave}")
            print(f"Nivel de seguridad:  {nivel}")

        elif opcion == "2":
            try:
                cantidad = int(input("¿Cuántas contraseñas deseas generar?: "))
                longitud = int(input("Longitud de cada contraseña (mínimo 8): "))
                if cantidad <= 0 or longitud < 8:
                    print("Ingresa valores válidos.")
                    continue
            except ValueError:
                print("Error: Ingresa solo números enteros.")
                continue

            caracteres = obtener_conjunto_caracteres(True, True, True, True)
            lote = [generar_contrasena(longitud, caracteres) for _ in range(cantidad)]

            # Uso de filter (programación funcional) para seleccionar solo las Muy Fuertes
            fuertes = list(filter(lambda c: evaluar_fortaleza(c).startswith("Muy Fuerte"), lote))

            print(f"\nSe generaron {cantidad} contraseñas. Contraseñas 'Muy Fuertes' encontradas ({len(fuertes)}):")
            for idx, clave in enumerate(fuertes, start=1):
                print(f"  {idx}. {clave}")

        elif opcion == "3":
            clave_usuario = input("Ingresa la contraseña a evaluar: ")
            print(f"Resultado del análisis: {evaluar_fortaleza(clave_usuario)}")

        elif opcion == "4":
            print("\nSaliendo del sistema. ¡Mantén tus cuentas seguras!")
            break

        else:
            print("Opción inválida. Intenta nuevamente.")


if __name__ == "__main__":
    main()