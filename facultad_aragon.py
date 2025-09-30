class Curso:
    def __init__(self, nombre, codigo, profesor, capacidad):
        self.__nombre = nombre
        self.__codigo = codigo
        self.__profesor = profesor
        self.__capacidad = int(capacidad)
        self.__estudiantesInscriptos = []

    def getCodigo(self):
        return self.__codigo

    def agregarEstudiante(self, estudiante):
        if self.cuposDisponibles() and estudiante not in self.__estudiantesInscriptos:
            self.__estudiantesInscriptos.append(estudiante)
            return True
        else:
            return False

    def cuposDisponibles(self):
        return len(self.__estudiantesInscriptos) < self.__capacidad

    def bajaEstudiante(self, estudiante):
        if estudiante in self.__estudiantesInscriptos:
            self.__estudiantesInscriptos.remove(estudiante)

    def listadoEstudiantes(self):
        if not self.__estudiantesInscriptos:
            print("No hay estudiantes inscriptos.")
        for estudiante in self.__estudiantesInscriptos:
            print(f"- {estudiante.getMatricula()} - {estudiante.getNombre()} {estudiante.getApellido()}")

    def __str__(self):
        return f"Codigo: {self.__codigo} - Nombre: {self.__nombre} - Profesor: {self.__profesor} - Inscriptos: {len(self.__estudiantesInscriptos)} - Cupos disponibles: {self.__capacidad - len(self.__estudiantesInscriptos)}"


class Estudiante:
    def __init__(self, nombre, apellido, matricula, carrera):
        self.__nombre = nombre
        self.__apellido = apellido
        self.__matricula = matricula
        self.__carrera = carrera
        self.__cursos = []

    def getMatricula(self):
        return self.__matricula

    def getNombre(self):
        return self.__nombre

    def getApellido(self):
        return self.__apellido

    def inscribeCurso(self, curso):
        if curso not in self.__cursos:
            self.__cursos.append(curso)

    def bajaCurso(self, curso):
        if curso in self.__cursos:
            self.__cursos.remove(curso)

    def listadoCursos(self):
        if not self.__cursos:
            print("No está inscripto en ningún curso.")
        for curso in self.__cursos:
            print(f"- {curso.getCodigo()} - {curso}")

    def __str__(self):
        retorno = f"{self.__matricula} - {self.__apellido}, {self.__nombre} - Carrera: {self.__carrera}\n"
        retorno += "Cursos inscriptos:\n"
        if not self.__cursos:
            retorno += "  Ninguno\n"
        else:
            for curso in self.__cursos:
                retorno += f"  {curso.getCodigo()} - {curso.__str__()}\n"
        return retorno


class Facultad:
    def __init__(self):
        self.__estudiantes = []
        self.__cursos = []

    def altaEstudiante(self, nombre, apellido, matricula, carrera):
        if any(est.getMatricula() == matricula for est in self.__estudiantes):
            print("Ya existe un estudiante con esa matrícula.")
            return
        estudiante = Estudiante(nombre, apellido, matricula, carrera)
        self.__estudiantes.append(estudiante)
        print(f"Estudiante '{nombre} {apellido}' agregado correctamente.")

    def bajaEstudiante(self, matricula):
        estudiante = self.getEstudiante(matricula)
        if estudiante:
            for curso in list(estudiante._Estudiante__cursos):
                curso.bajaEstudiante(estudiante)
                estudiante.bajaCurso(curso)
            self.__estudiantes.remove(estudiante)
            print(f"Estudiante con matrícula {matricula} eliminado.")
        else:
            print("Estudiante no encontrado.")

    def getEstudiante(self, matricula):
        for estudiante in self.__estudiantes:
            if estudiante.getMatricula() == matricula:
                return estudiante
        return None

    def altaCurso(self, nombre, codigo, profesor, capacidad):
        if any(c.getCodigo() == codigo for c in self.__cursos):
            print("Ya existe un curso con ese código.")
            return
        curso = Curso(nombre, codigo, profesor, capacidad)
        self.__cursos.append(curso)
        print(f"Curso '{nombre}' agregado correctamente.")

    def bajaCurso(self, codigo):
        curso = self.getCurso(codigo)
        if curso:
            for estudiante in list(curso._Curso__estudiantesInscriptos):
                estudiante.bajaCurso(curso)
            self.__cursos.remove(curso)
            print(f"Curso con código {codigo} eliminado.")
        else:
            print("Curso no encontrado.")

    def getCurso(self, codigo):
        for curso in self.__cursos:
            if curso.getCodigo() == codigo:
                return curso
        return None

    def inscribirEstudianteCurso(self, matricula, codigo):
        estudiante = self.getEstudiante(matricula)
        curso = self.getCurso(codigo)
        if estudiante and curso:
            if curso.agregarEstudiante(estudiante):
                estudiante.inscribeCurso(curso)
                print(f"Estudiante {estudiante.getNombre()} inscripto en curso {curso.getCodigo()}.")
            else:
                print("No hay cupos disponibles o el estudiante ya se encuentra inscripto.")
        else:
            print("Estudiante o curso no encontrado.")

    def bajaEstudianteCurso(self, matricula, codigo):
        estudiante = self.getEstudiante(matricula)
        curso = self.getCurso(codigo)
        if estudiante and curso:
            curso.bajaEstudiante(estudiante)
            estudiante.bajaCurso(curso)
            print(f"Estudiante {estudiante.getNombre()} dado de baja del curso {curso.getCodigo()}.")
        else:
            print("Estudiante o curso no encontrado.")

    def listadoEstudiantes(self):
        if not self.__estudiantes:
            print("No hay estudiantes registrados.")
        for estudiante in self.__estudiantes:
            print(estudiante)

    def listadoCursos(self):
        if not self.__cursos:
            print("No hay cursos registrados.")
        for curso in self.__cursos:
            print(curso)


def menu():
    facultad = Facultad()
    opcion = 0

    while opcion != 10:
        print("\n=== MENÚ DE FACULTAD ===")
        print("1. Registrar un nuevo estudiante")
        print("2. Dar de baja estudiante")
        print("3. Inscribir un estudiante a un curso")
        print("4. Dar de baja un estudiante de un curso")
        print("5. Consultar listado de estudiantes")
        print("6. Consultar estudiantes dentro de un curso")
        print("7. Agregar un curso nuevo")
        print("8. Eliminar un curso")
        print("9. Consultar cursos")
        print("10. Salir")

        try:
            opcion = int(input("Ingrese la opción: "))
        except ValueError:
            print("Opción inválida.")
            continue

        if opcion == 1:
            nombre = input("Nombre: ")
            apellido = input("Apellido: ")
            matricula = input("Matrícula: ")
            carrera = input("Carrera: ")
            facultad.altaEstudiante(nombre, apellido, matricula, carrera)

        elif opcion == 2:
            matricula = input("Matrícula del estudiante a eliminar: ")
            facultad.bajaEstudiante(matricula)

        elif opcion == 3:
            matricula = input("Matrícula del estudiante: ")
            codigo = input("Código del curso: ")
            facultad.inscribirEstudianteCurso(matricula, codigo)

        elif opcion == 4:
            matricula = input("Matrícula del estudiante: ")
            codigo = input("Código del curso: ")
            facultad.bajaEstudianteCurso(matricula, codigo)

        elif opcion == 5:
            facultad.listadoEstudiantes()

        elif opcion == 6:
            codigo = input("Código del curso: ")
            curso = facultad.getCurso(codigo)
            if curso:
                print(f"Estudiantes inscriptos en {curso.getCodigo()}:")
                curso.listadoEstudiantes()
            else:
                print("Curso no encontrado.")

        elif opcion == 7:
            nombre = input("Nombre del curso: ")
            codigo = input("Código: ")
            profesor = input("Profesor: ")
            capacidad = input("Capacidad máxima de estudiantes: ")
            facultad.altaCurso(nombre, codigo, profesor, capacidad)

        elif opcion == 8:
            codigo = input("Código del curso a eliminar: ")
            facultad.bajaCurso(codigo)

        elif opcion == 9:
            facultad.listadoCursos()

        elif opcion == 10:
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida. Intente de nuevo.")


if __name__ == "__main__":
    menu()
