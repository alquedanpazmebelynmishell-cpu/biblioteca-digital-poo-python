from modelos.libro import Libro
from modelos.usuario import Usuario
from servicios.biblioteca_servicio import BibliotecaServicio

def menu():
    print("\n--- Biblioteca Digital ---")
    print("1. Agregar libro")
    print("2. Quitar libro")
    print("3. Registrar usuario")
    print("4. Eliminar usuario")
    print("5. Prestar libro")
    print("6. Devolver libro")
    print("7. Buscar libro")
    print("8. Listar libros de usuario")
    print("9. Salir")

biblioteca = BibliotecaServicio()

while True:
    menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        titulo = input("Título: ")
        autor = input("Autor: ")
        categoria = input("Categoría: ")
        isbn = input("ISBN: ")
        biblioteca.agregar_libro(Libro(titulo, autor, categoria, isbn))

    elif opcion == "2":
        isbn = input("ISBN del libro: ")
        biblioteca.quitar_libro(isbn)

    elif opcion == "3":
        nombre = input("Nombre del usuario: ")
        user_id = input("ID del usuario: ")
        biblioteca.registrar_usuario(Usuario(nombre, user_id))

    elif opcion == "4":
        user_id = input("ID del usuario: ")
        biblioteca.eliminar_usuario(user_id)

    elif opcion == "5":
        isbn = input("ISBN del libro: ")
        user_id = input("ID del usuario: ")
        biblioteca.prestar_libro(isbn, user_id)

    elif opcion == "6":
        isbn = input("ISBN del libro: ")
        user_id = input("ID del usuario: ")
        biblioteca.devolver_libro(isbn, user_id)

    elif opcion == "7":
        criterio = input("Buscar por (titulo/autor/categoria): ").lower()
        valor = input("Ingrese valor: ")

        if criterio == "titulo":
            resultados = biblioteca.buscar_por_titulo(valor)
        elif criterio == "autor":
            resultados = biblioteca.buscar_por_autor(valor)
        elif criterio == "categoria":
            resultados = biblioteca.buscar_por_categoria(valor)
        else:
            resultados = []

        for libro in resultados:
            print(libro)

    elif opcion == "8":
        user_id = input("ID del usuario: ")
        libros = biblioteca.listar_libros_usuario(user_id)
        if libros:
            for libro in libros:
                print(libro)
        else:
            print("Sin libros o usuario no encontrado.")

    elif opcion == "9":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida.")