Programa para calcular el valor de una compra

Nombre del estudiante: yiner junior balanoa arrieta
Programa: Técnico Laboral por Competencias en Asistente de Desarrollo de Software
Asignatura: Lógica de Programación

1. Descripción del programa

Este programa permite calcular el valor de una compra a partir del precio y la cantidad de cada producto. Valida los datos ingresados, calcula los subtotales y obtiene el total de la compra.

2. Entradas

* Nombre del producto.
* Precio del producto.
* Cantidad de unidades.

3. Proceso

1. Se crea una lista con los productos.
2. Se inicializa el acumulador total en cero.
3. Se recorre la lista utilizando un ciclo for.
4. Se verifica que el precio sea válido y que la cantidad sea un entero mayor que cero.
5. Si los datos son inválidos, se muestra un mensaje y se continúa con el siguiente producto.
6. Se calcula el subtotal multiplicando el precio por la cantidad.
7. Se acumulan los subtotales para obtener el total de la compra.

4. Salidas

* Nombre de cada producto.
* Subtotal de cada producto.
* Total general de la compra.
* Mensaje de producto inválido cuando corresponda.

5. Pseudocódigo

INICIO
    Crear lista de productos
    total = 0
    PARA cada producto EN productos HACER
        Obtener precio y cantidad
        SI precio < 0 O cantidad no es entero O cantidad <= 0
            Mostrar "Producto inválido"
            CONTINUAR
        FIN SI
        subtotal = precio * cantidad
        Mostrar nombre y subtotal
        total = total + subtotal
    FIN PARA
    Mostrar "Total de compra:", total
FIN

6. Prueba de escritorio

Producto	Operación	Subtotal	Total acumulado
Cuaderno	5000 × 2	10000	10000
Lápiz	2000 × 3	6000	16000

Resultado final: 16000

7. Resultado de la ejecución

Cuaderno 10000
Lápiz 6000
Total de compra: 16000

8. Prueba con cantidad inválida

Si la cantidad del Lápiz cambia a cero, el programa muestra:

Cuaderno 10000
Producto inválido
Total de compra: 10000

Esto sucede porque la cantidad debe ser un número entero mayor que cero.

9. Conclusión


10. Instrucciones de ejecución

Requisitos:
- Tener Python instalado en el computador.
- Tener descargado el proyecto.

Pasos para ejecutar:
1. Abrir la carpeta del proyecto en Visual Studio Code.
2. Abrir la terminal.
3. Escribir el siguiente comando:

python compra.py

4. Presionar Enter para ejecutar el programa.

11. Autor

Estudiante: Yiner Junior Balanoa Arrieta.

Proyecto académico desarrollado para la asignatura Lógica de Programación.
Con este ejercicio se aplicaron listas, funciones, ciclos, condicionales, validaciones y acumuladores en Python para resolver el cálculo del valor de una compra.