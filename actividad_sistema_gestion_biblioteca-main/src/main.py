# Importa tus módulos aquí
#Para opcion #1
from data.biblioteca import libros
from utils.operaciones import mostrar_disponibles

#Para opcione #2
from utils.operaciones import buscar_por_paginas

#Para opcion #3
from utils.operaciones import contar_libros,promedio_paginas

#Para opcion #4
from utils.operaciones import agregar_categoria
categorias = set()

continuar = "s"

while continuar == "s":
    print("\n=== BIBLIOTECA ===")
    print("1. Ver libros disponibles")
    print("2. Buscar libros cortos (menos de 400 páginas)")
    print("3. Ver estadísticas")
    print("4. Agregar categoría (ejemplo: Romance, Aventura)")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        # Llama a mostrar_disponibles()
        mostrar_disponibles(libros) 
        pass
    elif opcion == "2":
        # Llama a buscar_por_paginas()
        buscar_por_paginas(libros, 400)
        pass
    elif opcion == "3":
        # Llama contar_libros()
        # Llama promedio_paginas()
        print(f"Total de libros: {contar_libros(libros)}")
        print(f"Promedio de páginas: {promedio_paginas(libros)}")
        pass
    elif opcion == "4":
        # Llama a agregar_categoria()
        categoria = input("Ingrese la nueva categoría: ")
        agregar_categoria(categorias, categoria)
        print(f"Categoría '{categoria}' agregada.")
        pass
    elif opcion =="5":
        print ("cerrando programa...")
        continuar = "n"
    # ... completa las demás opciones
