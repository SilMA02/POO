class Libro:
    def __init__(self, titulo, autor, isbn):
        self.__titulo = titulo
        self.__autor = autor
        self.__isbn = isbn
        self.__estadoDisponible = True
        self.__prestado_a = None

    def prestar(self, miembro):
        if self.__estadoDisponible:
            self.__estadoDisponible = False
            self.__prestado_a = miembro
            return True
        else:
            return False

    def devolver(self):
        self.__estadoDisponible = True
        self.__prestado_a = None

    def get_isbn(self):
        return self.__isbn

    def get_estado(self):
        return self.__estadoDisponible

    def get_autor(self):
        return self.__autor    

    def get_titulo(self):
        return self.__titulo

    def get_prestado_a(self):
        return self.__prestado_a

    def __str__(self):
        if self.__estadoDisponible:
            return f"Titulo: {self.__titulo} - Autor: {self.__autor} - ISBN: {self.__isbn} - Estado: Disponible"
        else:
            return f"Titulo: {self.__titulo} - Autor: {self.__autor} - ISBN: {self.__isbn} - Estado: Prestado a {self.__prestado_a.get_nombre()}({self.__prestado_a.get_id()})"


class Miembro:
    def __init__(self, nombre, id):
        self.__nombre = nombre
        self.__id = id
        self.__libros_prestados = []

    def get_id(self):
        return self.__id

    def get_nombre(self):
        return self.__nombre

    def pedir_prestado(self, libro):
        if libro.prestar(self):
            self.__libros_prestados.append(libro)
            print(f"{self.__nombre} ha tomado prestado '{libro.get_titulo()}'")
        else:
            print(f"El libro '{libro.get_titulo()}' no está disponible")

    def devolver_libro(self, libro):
        if libro in self.__libros_prestados:
            libro.devolver()
            self.__libros_prestados.remove(libro)
            print(f"{self.__nombre} ha devuelto '{libro.get_titulo()}'")
        else:
            print(f"{self.__nombre} no tiene prestado '{libro.get_titulo()}'")

    def get_libros_prestados(self):
        return self.__libros_prestados

    def __str__(self):
        libros = ", ".join([libro.get_titulo() for libro in self.__libros_prestados]) or "Ninguno"
        return f"ID: {self.__id} - Nombre: {self.__nombre} - Libros prestados: {libros}"


class Biblioteca:
    def __init__(self):
        self.miembros = []
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def agregar_miembro(self, miembro):
        self.miembros.append(miembro)

    def eliminar_libro(self, libro):
        if libro in self.libros:
            self.libros.remove(libro)

    def eliminar_miembro(self, miembro):
        if miembro in self.miembros:
            self.miembros.remove(miembro)

    def mostrar_libros(self):
        for libro in self.libros:
            print(libro)

    def mostrar_miembros(self):
        for miembro in self.miembros:
            print(miembro)

    def consultar_libros_por_autor(self, autor):
        encontrados = [libro for libro in self.libros if libro.get_autor().lower() == autor.lower()]
        for libro in encontrados:
            print(libro)
        if not encontrados:
            print("No se encontraron libros de ese autor.")


def menu():
    biblioteca = Biblioteca()

    while True:
        print("\n=== MENÚ DE BIBLIOTECA ===")
        print("1 - Agregar Libro")
        print("2 - Agregar Miembro")
        print("3 - Prestar Libro")
        print("4 - Devolver Libro")
        print("5 - Mostrar Todos los Libros")
        print("6 - Mostrar Todos los Miembros")
        print("7 - Consultar Libros por Autor")
        print("8 - Salir")

        opcion = input("Ingrese opción: ")

        if opcion == "1":
            titulo = input("Título del libro: ")
            autor = input("Autor: ")
            isbn = input("ISBN: ")
            libro = Libro(titulo, autor, isbn)
            biblioteca.agregar_libro(libro)
            print(f"Libro '{titulo}' agregado correctamente.")

        elif opcion == "2":
            nombre = input("Nombre del miembro: ")
            id_miembro = input("ID del miembro: ")
            miembro = Miembro(nombre, id_miembro)
            biblioteca.agregar_miembro(miembro)
            print(f"Miembro '{nombre}' agregado correctamente.")

        elif opcion == "3":
            id_miembro = input("ID del miembro que solicita el libro: ")
            miembro = next((m for m in biblioteca.miembros if m.get_id() == id_miembro), None)
            if not miembro:
                print("Miembro no encontrado.")
                continue

            disponibles = [libro for libro in biblioteca.libros if libro.get_estado()]
            if not disponibles:
                print("No hay libros disponibles para prestar.")
                continue

            print("Libros disponibles:")
            for idx, libro in enumerate(disponibles):
                print(f"{idx + 1} - {libro.get_titulo()} de {libro.get_autor()}")

            seleccion = input("Seleccione el número del libro a prestar: ")
            if seleccion.isdigit() and 0 < int(seleccion) <= len(disponibles):
                miembro.pedir_prestado(disponibles[int(seleccion)-1])
            else:
                print("Selección inválida.")

        elif opcion == "4":
            id_miembro = input("ID del miembro que devuelve el libro: ")
            miembro = next((m for m in biblioteca.miembros if m.get_id() == id_miembro), None)
            if not miembro:
                print("Miembro no encontrado.")
                continue

            prestados = miembro.get_libros_prestados()
            if not prestados:
                print("El miembro no tiene libros prestados.")
                continue

            print("Libros prestados:")
            for idx, libro in enumerate(prestados):
                print(f"{idx + 1} - {libro.get_titulo()} de {libro.get_autor()}")

            seleccion = input("Seleccione el número del libro a devolver: ")
            if seleccion.isdigit() and 0 < int(seleccion) <= len(prestados):
                miembro.devolver_libro(prestados[int(seleccion)-1])
            else:
                print("Selección inválida.")

        elif opcion == "5":
            print("\n--- TODOS LOS LIBROS ---")
            biblioteca.mostrar_libros()

        elif opcion == "6":
            print("\n--- TODOS LOS MIEMBROS ---")
            biblioteca.mostrar_miembros()

        elif opcion == "7":
            autor = input("Ingrese el autor a consultar: ")
            biblioteca.consultar_libros_por_autor(autor)

        elif opcion == "8":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")


if __name__ == "__main__":
    menu()
