class Usuario:
    def __init__(self, nombre, user_id):
        self.__nombre = nombre
        self.__id = user_id
        # Lista de libros prestados (requisito)
        self.__libros_prestados = []

    def get_nombre(self):
        return self.__nombre

    def get_id(self):
        return self.__id

    def get_libros_prestados(self):
        return self.__libros_prestados

    def prestar_libro(self, libro):
        self.__libros_prestados.append(libro)

    def devolver_libro(self, isbn):
        for libro in self.__libros_prestados:
            if libro.get_isbn() == isbn:
                self.__libros_prestados.remove(libro)
                return libro
        return None