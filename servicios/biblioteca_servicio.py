class BibliotecaServicio:
    def __init__(self):
        # Diccionario de libros disponibles (ISBN : Libro)
        self.__libros = {}
        # Diccionario de usuarios (ID : Usuario)
        self.__usuarios = {}
        # Set para IDs únicos
        self.__ids_usuarios = set()

    # ---------- LIBROS ----------
    def agregar_libro(self, libro):
        if libro.get_isbn() in self.__libros:
            print("El libro ya existe.")
        else:
            self.__libros[libro.get_isbn()] = libro
            print("Libro agregado correctamente.")

    def quitar_libro(self, isbn):
        if isbn in self.__libros:
            del self.__libros[isbn]
            print("Libro eliminado.")
        else:
            print("Libro no encontrado.")

    # ---------- USUARIOS ----------
    def registrar_usuario(self, usuario):
        if usuario.get_id() in self.__ids_usuarios:
            print("ID de usuario ya registrado.")
        else:
            self.__usuarios[usuario.get_id()] = usuario
            self.__ids_usuarios.add(usuario.get_id())
            print("Usuario registrado.")

    def eliminar_usuario(self, user_id):
        if user_id in self.__usuarios:
            del self.__usuarios[user_id]
            self.__ids_usuarios.remove(user_id)
            print("Usuario eliminado.")
        else:
            print("Usuario no encontrado.")

    # ---------- PRÉSTAMOS ----------
    def prestar_libro(self, isbn, user_id):
        if isbn not in self.__libros:
            print("Libro no disponible.")
            return

        if user_id not in self.__usuarios:
            print("Usuario no registrado.")
            return

        libro = self.__libros.pop(isbn)
        self.__usuarios[user_id].prestar_libro(libro)
        print("Libro prestado correctamente.")

    def devolver_libro(self, isbn, user_id):
        if user_id not in self.__usuarios:
            print("Usuario no registrado.")
            return

        libro = self.__usuarios[user_id].devolver_libro(isbn)
        if libro:
            self.__libros[isbn] = libro
            print("Libro devuelto.")
        else:
            print("El usuario no tiene ese libro.")

    # ---------- BÚSQUEDAS ----------
    def buscar_por_titulo(self, titulo):
        return [l for l in self.__libros.values() if l.get_titulo().lower() == titulo.lower()]

    def buscar_por_autor(self, autor):
        return [l for l in self.__libros.values() if l.get_autor().lower() == autor.lower()]

    def buscar_por_categoria(self, categoria):
        return [l for l in self.__libros.values() if l.get_categoria().lower() == categoria.lower()]

    # ---------- LISTADO ----------
    def listar_libros_usuario(self, user_id):
        if user_id in self.__usuarios:
            return self.__usuarios[user_id].get_libros_prestados()
        return None