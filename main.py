import random
import string

# ==========================================================
# FUNCIÓN 1: Evaluar la seguridad de la contraseña
# ==========================================================
def evaluar_seguridad(contrasena):
    """
    Analiza la contraseña generada y devuelve un nivel de seguridad
    usando estructuras condicionales (if / elif / else).
    """
    tiene_mayus = any(c.isupper() for c in contrasena)
    tiene_minus = any(c.islower() for c in contrasena)
    tiene_num = any(c.isdigit() for c in contrasena)
    tiene_simbolo = any(c in string.punctuation for c in contrasena)

    criterios = sum([tiene_mayus, tiene_minus, tiene_num, tiene_simbolo])

    if len(contrasena) >= 12 and criterios >= 3:
        return "ALTA (Muy segura)"
    elif len(contrasena) >= 8 and criterios >= 2:
        return "MEDIA (Aceptable)"
    else:
        return "BAJA (Se recomienda mejorarla)"


# ==========================================================
# FUNCIÓN 2: Generar la contraseña personalizada
# ==========================================================
def generar_contrasena():
    print("\n--- CONFIGURACIÓN DE CONTRASEÑA ---")

    # Bucle while para validar que la longitud sea un número válido (mínimo 6)
    while True:
        try:
            longitud = int(input("Ingresa la longitud deseada (mínimo 6, recomendado 12+): "))
            if longitud >= 6:
                break
            else:
                print("Error: La longitud debe ser de al menos 6 caracteres.")
        except ValueError:
            print("Error: Por favor, ingresa un número entero.")

    # Condicionales para armar el conjunto de caracteres disponibles
    caracteres = string.ascii_lowercase

    incluir_mayus = input("¿Incluir mayúsculas? (s/n): ").strip().lower()
    if incluir_mayus == 's':
        caracteres += string.ascii_uppercase

    incluir_numeros = input("¿Incluir números? (s/n): ").strip().lower()
    if incluir_numeros == 's':
        caracteres += string.digits

    incluir_simbolos = input("¿Incluir símbolos especiales? (s/n): ").strip().lower()
    if incluir_simbolos == 's':
        caracteres += "!@#$%^&*()-_=+"

    # Bucle for para construir la contraseña carácter por carácter
    contrasena = ""
    for _ in range(longitud):
        contrasena += random.choice(caracteres)

    nivel = evaluar_seguridad(contrasena)

    print("\n========================================")
    print(f"Contraseña generada: {contrasena}")
    print(f"Nivel de seguridad:  {nivel}")
    print("========================================")

    return contrasena


# ==========================================================
# FUNCIÓN PRINCIPAL: Menú interactivo
# ==========================================================
def main():
    historial = []

    # Bucle principal para mantener el programa activo hasta que el usuario salga
    while True:
        print("\n=== GENERADOR SEGURO DE CONTRASEÑAS ===")
        print("1. Generar nueva contraseña")
        print("2. Ver historial de la sesión")
        print("3. Salir")

        opcion = input("Selecciona una opción (1-3): ").strip()

        if opcion == '1':
            nueva = generar_contrasena()
            historial.append(nueva)
        elif opcion == '2':
            print("\n--- HISTORIAL DE CONTRASEÑAS ---")
            if len(historial) == 0:
                print("Aún no has generado ninguna contraseña.")
            else:
                for i, clave in enumerate(historial, start=1):
                    print(f"{i}. {clave}")
        elif opcion == '3':
            print("Saliendo del sistema. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


# Punto de entrada del programa
if __name__ == "__main__":
    main()