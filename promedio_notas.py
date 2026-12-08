print("CALCULADORA DE PROMEDIO DE NOTAS")

nombre = input("Ingrese el nombre del estudiante: ")


def pedir_nota(numero):
    while True:
        texto = input("Ingrese la nota " + str(numero) + " (0 a 100): ")
        try:
            nota = float(texto)
        except ValueError:
            print("Error: debe escribir un número.")
            continue
        if 0 <= nota <= 100:
            return nota
        print("Error: la nota debe estar entre 0 y 100.")


nota1 = pedir_nota(1)
nota2 = pedir_nota(2)
nota3 = pedir_nota(3)

promedio = (nota1 + nota2 + nota3) / 3

print("\nRESULTADO")
print("Estudiante:", nombre)
print("Promedio:", round(promedio, 2))

if promedio >= 51:
    print("Estado: APROBADO")
else:
    print("Estado: REPROBADO")