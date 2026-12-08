# Manual de Usuario

## 1. Propósito
Este manual explica cómo utilizar la Calculadora de Promedio de Notas para obtener el promedio de tres notas y saber si el estudiante está aprobado.

## 2. Inicio
1. Abrir la carpeta del proyecto en Visual Studio Code.
2. Abrir una terminal.
3. Ejecutar el archivo promedio_notas.py.
4. Esperar que aparezca el mensaje CALCULADORA DE PROMEDIO DE NOTAS.

## 3. Calcular un promedio
1. Escribir el nombre del estudiante y presionar Enter.
2. Escribir la primera nota y presionar Enter.
3. Escribir la segunda nota y presionar Enter.
4. Escribir la tercera nota y presionar Enter.
5. Revisar el resultado mostrado al finalizar.

## 4. Resultado esperado
El sistema muestra el nombre del estudiante, el promedio de las tres notas y el estado: APROBADO si el promedio es 51 o más, o REPROBADO si es menor.

## 5. Problemas comunes
- Si aparece el mensaje "Error: debe escribir un número", se escribió texto en lugar de una nota. Escribir nuevamente la nota usando solo números.
- Si aparece el mensaje "Error: la nota debe estar entre 0 y 100", la nota está fuera del rango. Escribir una nota entre 0 y 100.
- Si se escribe una nota con coma, por ejemplo 55,5, el sistema la rechaza. Usar punto decimal, por ejemplo 55.5.
- Si el programa no inicia, verificar que Python esté instalado.

## 6. Evidencia del sistema
![Ejecución de la calculadora de promedio](img/promedio.png)