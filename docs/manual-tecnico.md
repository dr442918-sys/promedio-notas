# Manual Técnico

## 1. Descripción técnica
El proyecto es una aplicación de consola escrita en un solo archivo. Recibe datos por teclado, valida las notas, calcula el promedio aritmético y muestra el resultado en pantalla.

## 2. Tecnología utilizada
- Lenguaje de programación: Python 3.
- Editor: Visual Studio Code.
- Documentación: Markdown.

## 3. Requisitos técnicos
- Python 3 instalado y agregado al PATH del sistema.
- Visual Studio Code o una terminal.
- No requiere librerías externas ni conexión a internet.

## 4. Estructura del proyecto
- README.md: presentación general del proyecto.
- promedio_notas.py: programa principal.
- docs: carpeta de documentación.
- manual-usuario.md: instrucciones de uso para el usuario.
- manual-tecnico.md: información técnica del proyecto.
- img: carpeta de imágenes de la documentación.
- promedio.png: captura de evidencia de la ejecución.

## 5. Preparación
1. Guardar todos los archivos dentro de la carpeta del proyecto.
2. Verificar que Python esté instalado comprobando su versión desde la terminal.
3. Abrir la carpeta del proyecto en Visual Studio Code.

## 6. Ejecución
Abrir una terminal en la carpeta del proyecto y ejecutar el archivo promedio_notas.py con el intérprete de Python.

## 7. Funcionamiento
El programa muestra un título y solicita el nombre del estudiante. Luego usa la función pedir_nota tres veces. Esta función repite la pregunta hasta que el dato se pueda convertir a número decimal y esté entre 0 y 100. Con las tres notas calcula el promedio sumándolas y dividiendo entre 3. Finalmente muestra el promedio redondeado a dos decimales y una condición decide el estado: APROBADO si el promedio es mayor o igual a 51, o REPROBADO en caso contrario.