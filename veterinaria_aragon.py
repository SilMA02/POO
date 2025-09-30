from datetime import datetime

class VeterinariaError(Exception):
    pass

class EdadInvalidaError(VeterinariaError):
    pass

class EntidadNoEncontradaError(VeterinariaError):
    pass

class HorarioNoDisponibleError(VeterinariaError):
    pass

class StockInsuficienteError(VeterinariaError):
    pass

class DatosInvalidosError(VeterinariaError):
    pass

class Persona:
    def __init__(self, dni, nombre, direccion, telefono):
        self.__dni = dni
        self.__nombre = nombre
        self.__direccion = direccion
        self.__telefono = telefono

    def __str__(self):
        return f"{self.__nombre} - {self.__telefono}"

    def getDni(self):
        return self.__dni

    def getNombre(self):
        return self.__nombre

    def getDireccion(self):
        return self.__direccion

    def getTelefono(self):
        return self.__telefono

    def setDireccion(self, direccion):
        self.__direccion = direccion

    def setTelefono(self, telefono):
        self.__telefono = telefono

class Cliente(Persona):
    def __init__(self, dni, nombre, direccion, telefono):
        super().__init__(dni, nombre, direccion, telefono)
        self.__mascotas = []

    def agregarMascota(self, mascota):
        if not isinstance(mascota, Mascota):
            raise DatosInvalidosError("Debe pasar una instancia de Mascota.")
        self.__mascotas.append(mascota)

    def eliminarMascotaPorId(self, id_mascota):
        for m in list(self.__mascotas):
            if m.getId() == id_mascota:
                self.__mascotas.remove(m)
                return
        raise EntidadNoEncontradaError("Mascota no encontrada en este cliente.")

    def getMascotas(self):
        return list(self.__mascotas)


class Veterinario(Persona):
    def __init__(self, dni, nombre, direccion, telefono, matricula, especialidad, disponibilidad):
        super().__init__(dni, nombre, direccion, telefono)
        self.__matricula = matricula
        self.__especialidad = especialidad
        self.__disponibilidad = disponibilidad if disponibilidad is not None else []

    def __str__(self):
        return (f"Veterinario: {self.getNombre()} - Matrícula: {self.__matricula} - "
                f"Esp: {self.__especialidad} - Dirección: {self.getDireccion()} - "
                f"Tel: {self.getTelefono()} - DNI: {self.getDni()} - "
                f"Disponibilidad: {self.getDisponibilidad()}")

    def getMatricula(self):
        return self.__matricula

    def getEspecialidad(self):
        return self.__especialidad

    def getDisponibilidad(self):
        return list(self.__disponibilidad)

    def trabajaElDia(self, fecha: datetime):
        return fecha.weekday() in self.__disponibilidad


class Mascota:
    __contador_id = 1

    def __init__(self, nombre, especie, raza, edad, propietario=None):
        if edad is None:
            raise DatosInvalidosError("Edad requerida")
        if isinstance(edad, int) and edad < 0:
            raise EdadInvalidaError("La edad de la mascota no puede ser negativa.")
        self.__id = Mascota.__contador_id
        Mascota.__contador_id += 1
        self.__nombre = nombre
        self.__especie = especie
        self.__raza = raza
        self.__edad = edad
        self.__propietario = propietario

    def getId(self):
        return self.__id

    def getNombre(self):
        return self.__nombre

    def getEspecie(self):
        return self.__especie

    def getRaza(self):
        return self.__raza

    def getEdad(self):
        return self.__edad

    def setEdad(self, edad):
        if edad < 0:
            raise EdadInvalidaError("Edad inválida")
        self.__edad = edad

    def setPropietario(self, cliente):
        self.__propietario = cliente

    def getPropietario(self):
        return self.__propietario

    def __str__(self):
        prop = self.__propietario.getNombre() if self.__propietario else "Sin propietario"
        return f"Mascota(id={self.__id}, {self.__nombre}, {self.__especie}, {self.__raza}, edad={self.__edad}, propietario={prop})"


class Producto:
    __contador_id = 1

    def __init__(self, nombre, categoria, precio, stock=0):
        if precio < 0:
            raise DatosInvalidosError("Precio no puede ser negativo.")
        if stock < 0:
            raise DatosInvalidosError("Stock no puede ser negativo.")
        self.__id = Producto.__contador_id
        Producto.__contador_id += 1
        self.__nombre = nombre
        self.__categoria = categoria
        self.__precio = precio
        self.__stock = stock

    def getId(self):
        return self.__id

    def getNombre(self):
        return self.__nombre

    def getCategoria(self):
        return self.__categoria

    def getPrecio(self):
        return self.__precio

    def getStock(self):
        return self.__stock

    def setPrecio(self, precio):
        if precio < 0:
            raise DatosInvalidosError("Precio inválido")
        self.__precio = precio

    def ajustarStock(self, delta):
        if self.__stock + delta < 0:
            raise StockInsuficienteError("Stock insuficiente")
        self.__stock += delta

    def __str__(self):
        return f"Producto(id={self.__id}, {self.__nombre}, {self.__categoria}, ${self.__precio:.2f}, stock={self.__stock})"


class Turno:
    __contador_id = 1

    def __init__(self, cliente: Cliente, mascota: Mascota, veterinario: Veterinario, fecha_hora: datetime, motivo=""):
        if mascota.getPropietario() is None:
            raise DatosInvalidosError("La mascota no tiene propietario asignado.")
        if mascota.getPropietario().getDni() != cliente.getDni():
            raise DatosInvalidosError("La mascota no pertenece al cliente proporcionado.")
        self.__id = Turno.__contador_id
        Turno.__contador_id += 1
        self.__cliente = cliente
        self.__mascota = mascota
        self.__veterinario = veterinario
        self.__fecha_hora = fecha_hora
        self.__motivo = motivo

    def getId(self):
        return self.__id

    def getCliente(self):
        return self.__cliente

    def getMascota(self):
        return self.__mascota

    def getVeterinario(self):
        return self.__veterinario

    def getFechaHora(self):
        return self.__fecha_hora

    def setFechaHora(self, nueva_fecha):
        self.__fecha_hora = nueva_fecha

    def __str__(self):
        return f"Turno(id={self.__id}, {self.__fecha_hora.strftime('%Y-%m-%d %H:%M')}, vet={self.__veterinario.getNombre()}, mascota={self.__mascota.getNombre()}, cliente={self.__cliente.getNombre()})"


class Venta:
    __contador_id = 1

    def __init__(self, cliente: Cliente, producto: Producto, cantidad: int, fecha=None):
        if cantidad <= 0:
            raise DatosInvalidosError("Cantidad debe ser mayor a cero.")
        if producto.getStock() < cantidad:
            raise StockInsuficienteError("Stock insuficiente para la venta.")
        self.__id = Venta.__contador_id
        Venta.__contador_id += 1
        self.__cliente = cliente
        self.__producto = producto
        self.__cantidad = cantidad
        self.__fecha = fecha if fecha else datetime.now()
        self.__total = producto.getPrecio() * cantidad
        producto.ajustarStock(-cantidad)

    def getId(self):
        return self.__id

    def getCliente(self):
        return self.__cliente

    def getProducto(self):
        return self.__producto

    def getCantidad(self):
        return self.__cantidad

    def getTotal(self):
        return self.__total

    def getFecha(self):
        return self.__fecha

    def __str__(self):
        return f"Venta(id={self.__id}, cliente={self.__cliente.getNombre()}, producto={self.__producto.getNombre()}, cantidad={self.__cantidad}, total={self.__total:.2f}, fecha={self.__fecha.strftime('%Y-%m-%d %H:%M')})"



class SistemaVeterinaria:
    def __init__(self):
        self.clientes_by_dni = {}
        self.mascotas_by_id = {}
        self.veterinarios_by_dni = {}
        self.productos_by_id = {}
        self.turnos_by_id = {}
        self.ventas_by_id = {}

    def crear_cliente(self, dni, nombre, direccion, telefono):
        if dni in self.clientes_by_dni:
            raise DatosInvalidosError("Ya existe un cliente con ese DNI.")
        c = Cliente(dni, nombre, direccion, telefono)
        self.clientes_by_dni[dni] = c
        return c

    def leer_cliente(self, dni):
        try:
            return self.clientes_by_dni[dni]
        except KeyError:
            raise EntidadNoEncontradaError("Cliente no encontrado.")

    def actualizar_cliente(self, dni, direccion=None, telefono=None, nombre=None):
        c = self.leer_cliente(dni)
        if direccion:
            c.setDireccion(direccion)
        if telefono:
            c.setTelefono(telefono)
        return c

    def eliminar_cliente(self, dni):
        c = self.leer_cliente(dni)
        for m in list(c.getMascotas()):
            self.eliminar_mascota(m.getId())
        del self.clientes_by_dni[dni]

    def listar_clientes(self):
        return list(self.clientes_by_dni.values())

    def crear_mascota(self, dni_cliente, nombre, especie, raza, edad):
        cliente = self.leer_cliente(dni_cliente)
        if isinstance(edad, int) and edad < 0:
            raise EdadInvalidaError("Edad negativa no permitida.")
        mascota = Mascota(nombre, especie, raza, edad, propietario=cliente)
        self.mascotas_by_id[mascota.getId()] = mascota
        cliente.agregarMascota(mascota)
        return mascota

    def leer_mascota(self, id_mascota):
        try:
            return self.mascotas_by_id[id_mascota]
        except KeyError:
            raise EntidadNoEncontradaError("Mascota no encontrada.")

    def actualizar_mascota(self, id_mascota, nombre=None, raza=None, edad=None):
        m = self.leer_mascota(id_mascota)
        if nombre:
            m._Mascota__nombre = nombre
        if raza:
            m._Mascota__raza = raza
        if edad is not None:
            m.setEdad(edad)
        return m

    def eliminar_mascota(self, id_mascota):
        m = self.leer_mascota(id_mascota)
        propietario = m.getPropietario()
        if propietario:
            propietario.eliminarMascotaPorId(id_mascota)
        del self.mascotas_by_id[id_mascota]

    def listar_mascotas(self):
        return list(self.mascotas_by_id.values())

    def agregar_veterinario(self, dni, nombre, direccion, telefono, matricula, especialidad, disponibilidad):
        if dni in self.veterinarios_by_dni:
            raise DatosInvalidosError("Ya existe veterinario con ese DNI.")
        v = Veterinario(dni, nombre, direccion, telefono, matricula, especialidad, disponibilidad)
        self.veterinarios_by_dni[dni] = v
        return v

    def leer_veterinario(self, dni):
        try:
            return self.veterinarios_by_dni[dni]
        except KeyError:
            raise EntidadNoEncontradaError("Veterinario no encontrado.")

    def actualizar_veterinario(self, dni, nombre=None, direccion=None, telefono=None, especialidad=None, disponibilidad=None):
        v = self.leer_veterinario(dni)
        if nombre:
            v._Persona__nombre = nombre
        if direccion:
            v.setDireccion(direccion)
        if telefono:
            v.setTelefono(telefono)
        if especialidad:
            v._Veterinario__especialidad = especialidad
        if disponibilidad is not None:
            v._Veterinario__disponibilidad = disponibilidad
        return v

    def eliminar_veterinario(self, dni):
        v = self.leer_veterinario(dni)
        for t in self.turnos_by_id.values():
            if t.getVeterinario().getDni() == dni:
                raise DatosInvalidosError("No se puede eliminar veterinario con turnos programados.")
        del self.veterinarios_by_dni[dni]

    def listar_veterinarios(self):
        return list(self.veterinarios_by_dni.values())

    def crear_turno(self, dni_cliente, id_mascota, dni_veterinario, fecha_hora: datetime, motivo=""):
        cliente = self.leer_cliente(dni_cliente)
        mascota = self.leer_mascota(id_mascota)
        vet = self.leer_veterinario(dni_veterinario)
        if not vet.trabajaElDia(fecha_hora):
            raise HorarioNoDisponibleError("El veterinario no trabaja ese día.")
        for t in self.turnos_by_id.values():
            if t.getVeterinario().getDni() == vet.getDni() and t.getFechaHora() == fecha_hora:
                raise HorarioNoDisponibleError("El veterinario ya tiene un turno ese día y hora.")
        turno = Turno(cliente, mascota, vet, fecha_hora, motivo)
        self.turnos_by_id[turno.getId()] = turno
        return turno

    def leer_turno(self, id_turno):
        try:
            return self.turnos_by_id[id_turno]
        except KeyError:
            raise EntidadNoEncontradaError("Turno no encontrado.")

    def actualizar_turno(self, id_turno, nueva_fecha_hora=None, motivo=None):
        t = self.leer_turno(id_turno)
        if nueva_fecha_hora:
            vet = t.getVeterinario()
            if not vet.trabajaElDia(nueva_fecha_hora):
                raise HorarioNoDisponibleError("El veterinario no trabaja ese día.")
            for ot in self.turnos_by_id.values():
                if ot.getId() != t.getId() and ot.getVeterinario().getDni() == vet.getDni() and ot.getFechaHora() == nueva_fecha_hora:
                    raise HorarioNoDisponibleError("Ya existe otro turno del veterinario a esa hora.")
            t.setFechaHora(nueva_fecha_hora)
        if motivo is not None:
            t._Turno__motivo = motivo
        return t

    def eliminar_turno(self, id_turno):
        self.leer_turno(id_turno)
        del self.turnos_by_id[id_turno]

    def listar_turnos(self):
        return list(self.turnos_by_id.values())

    def listar_turnos_por_veterinario(self, dni_veterinario):
        return [t for t in self.turnos_by_id.values() if t.getVeterinario().getDni() == dni_veterinario]

    def listar_turnos_por_mascota(self, id_mascota):
        return [t for t in self.turnos_by_id.values() if t.getMascota().getId() == id_mascota]

    def agregar_producto(self, nombre, categoria, precio, stock=0):
        p = Producto(nombre, categoria, precio, stock)
        self.productos_by_id[p.getId()] = p
        return p

    def leer_producto(self, id_producto):
        try:
            return self.productos_by_id[id_producto]
        except KeyError:
            raise EntidadNoEncontradaError("Producto no encontrado.")

    def actualizar_producto(self, id_producto, nombre=None, categoria=None, precio=None, stock=None):
        p = self.leer_producto(id_producto)
        if nombre:
            p._Producto__nombre = nombre
        if categoria:
            p._Producto__categoria = categoria
        if precio is not None:
            p.setPrecio(precio)
        if stock is not None:
            p._Producto__stock = stock
        return p

    def eliminar_producto(self, id_producto):
        for v in self.ventas_by_id.values():
            if v.getProducto().getId() == id_producto:
                raise DatosInvalidosError("No se puede eliminar producto con ventas registradas.")
        del self.productos_by_id[id_producto]

    def listar_productos(self):
        return list(self.productos_by_id.values())

    def registrar_venta(self, dni_cliente, id_producto, cantidad):
        cliente = self.leer_cliente(dni_cliente)
        producto = self.leer_producto(id_producto)
        venta = Venta(cliente, producto, cantidad)
        self.ventas_by_id[venta.getId()] = venta
        return venta

    def listar_ventas(self):
        return list(self.ventas_by_id.values())

    def totales_por_cliente(self):
        resumen = {}
        for v in self.ventas_by_id.values():
            dni = v.getCliente().getDni()
            if dni not in resumen:
                resumen[dni] = {'cliente': v.getCliente(), 'total': 0.0, 'ventas': []}
            resumen[dni]['total'] += v.getTotal()
            resumen[dni]['ventas'].append(v)
        return resumen


def mostrar_menu():
    print("\n=== VETERINARIA ===")
    print("1  - Registrar cliente")
    print("2  - Modificar cliente")
    print("3  - Eliminar cliente")
    print("4  - Listar clientes")
    print("5  - Registrar mascota (a cliente)")
    print("6  - Modificar mascota")
    print("7  - Eliminar mascota")
    print("8  - Listar mascotas")
    print("9  - Registrar veterinario")
    print("10 - Modificar veterinario")
    print("11 - Eliminar veterinario")
    print("12 - Listar veterinarios")
    print("13 - Agendar turno")
    print("14 - Modificar turno")
    print("15 - Cancelar turno")
    print("16 - Listar turnos")
    print("17 - Listar turnos por veterinario")
    print("18 - Listar turnos por mascota")
    print("19 - Registrar producto")
    print("20 - Modificar producto")
    print("21 - Eliminar producto")
    print("22 - Listar productos")
    print("23 - Registrar venta")
    print("24 - Listar ventas")
    print("25 - Totales por cliente (ventas)")
    print("0  - Salir")

def main():
    sistema = SistemaVeterinaria()
    while True:
        mostrar_menu()
        try:
            opcion = int(input("Opción: "))
        except ValueError:
            print("Ingrese un número válido.")
            continue

        try:
            if opcion == 0:
                print("Saliendo...")
                break

            elif opcion == 1:
                dni = input("DNI: ").strip()
                nombre = input("Nombre: ").strip()
                direccion = input("Dirección: ").strip()
                telefono = input("Teléfono: ").strip()
                sistema.crear_cliente(dni, nombre, direccion, telefono)
                print("Cliente registrado.")

            elif opcion == 2:
                dni = input("DNI cliente a modificar: ").strip()
                direccion = input("Nueva dirección (enter para no cambiar): ").strip()
                telefono = input("Nuevo teléfono (enter para no cambiar): ").strip()
                sistema.actualizar_cliente(dni, direccion if direccion else None, telefono if telefono else None)
                print("Cliente actualizado.")

            elif opcion == 3:
                dni = input("DNI cliente a eliminar: ").strip()
                sistema.eliminar_cliente(dni)
                print("Cliente eliminado.")

            elif opcion == 4:
                clientes = sistema.listar_clientes()
                if not clientes:
                    print("No hay clientes.")
                for c in clientes:
                    print(f"- {c.getDni()} | {c.getNombre()} | {c.getTelefono()} | {c.getDireccion()}")

            elif opcion == 5:
                dni = input("DNI cliente dueño de la mascota: ").strip()
                nombre = input("Nombre mascota: ").strip()
                especie = input("Especie: ").strip()
                raza = input("Raza: ").strip()
                edad_str = input("Edad (entero): ").strip()
                try:
                    edad = int(edad_str)
                except:
                    print("Edad inválida.")
                    continue
                mascota = sistema.crear_mascota(dni, nombre, especie, raza, edad)
                sistema.mascotas_by_id[mascota.getId()] = mascota
                print(f"Mascota creada con id {mascota.getId()}.")

            elif opcion == 6:
                idm = int(input("ID mascota a modificar: "))
                nombre = input("Nuevo nombre (enter para no cambiar): ").strip()
                raza = input("Nueva raza (enter para no cambiar): ").strip()
                edad_str = input("Nueva edad (enter para no cambiar): ").strip()
                edad = int(edad_str) if edad_str else None
                sistema.actualizar_mascota(idm, nombre if nombre else None, raza if raza else None, edad)
                print("Mascota actualizada.")

            elif opcion == 7:
                idm = int(input("ID mascota a eliminar: "))
                sistema.eliminar_mascota(idm)
                print("Mascota eliminada.")

            elif opcion == 8:
                mascotas = sistema.listar_mascotas()
                if not mascotas:
                    print("No hay mascotas.")
                for m in mascotas:
                    print(m)

            elif opcion == 9:
                dni = input("DNI veterinario: ").strip()
                nombre = input("Nombre: ").strip()
                direccion = input("Dirección: ").strip()
                telefono = input("Teléfono: ").strip()
                matricula = input("Matrícula: ").strip()
                especialidad = input("Especialidad: ").strip()
                dias = input("Disponibilidad (días separados por coma 0=lun..6=dom, ej:0,1,2): ").strip()
                try:
                    disponibilidad = [int(x) for x in dias.split(",") if x.strip() != ""]
                except:
                    disponibilidad = []
                sistema.agregar_veterinario(dni, nombre, direccion, telefono, matricula, especialidad, disponibilidad)
                print("Veterinario registrado.")

            elif opcion == 10:
                dni = input("DNI veterinario a modificar: ").strip()
                nombre = input("Nuevo nombre (enter para no cambiar): ").strip()
                direccion = input("Nueva dirección (enter para no cambiar): ").strip()
                telefono = input("Nuevo teléfono (enter para no cambiar): ").strip()
                especialidad = input("Nueva especialidad (enter para no cambiar): ").strip()
                dias = input("Nueva disponibilidad (ej:0,1,2) (enter para no cambiar): ").strip()
                disponibilidad = None
                if dias:
                    disponibilidad = [int(x) for x in dias.split(",") if x.strip() != ""]
                sistema.actualizar_veterinario(dni, nombre if nombre else None,
                                               direccion if direccion else None,
                                               telefono if telefono else None,
                                               especialidad if especialidad else None,
                                               disponibilidad)
                print("Veterinario actualizado.")

            elif opcion == 11:
                dni = input("DNI veterinario a eliminar: ").strip()
                sistema.eliminar_veterinario(dni)
                print("Veterinario eliminado.")

            elif opcion == 12:
                vets = sistema.listar_veterinarios()
                if not vets:
                    print("No hay veterinarios.")
                for v in vets:
                    print(v)

            elif opcion == 13:
                dni_cliente = input("DNI cliente: ").strip()
                id_mascota = int(input("ID mascota: "))
                dni_vet = input("DNI veterinario: ").strip()
                fecha_str = input("Fecha y hora (YYYY-MM-DD HH:MM): ").strip()
                try:
                    fecha = datetime.strptime(fecha_str, "%Y-%m-%d %H:%M")
                except:
                    print("Formato de fecha inválido.")
                    continue
                motivo = input("Motivo (opcional): ").strip()
                turno = sistema.crear_turno(dni_cliente, id_mascota, dni_vet, fecha, motivo)
                print("Turno creado:", turno)

            elif opcion == 14:
                idt = int(input("ID turno a modificar: "))
                fecha_str = input("Nueva fecha y hora (YYYY-MM-DD HH:MM) (enter para no cambiar): ").strip()
                nueva_fecha = None
                if fecha_str:
                    try:
                        nueva_fecha = datetime.strptime(fecha_str, "%Y-%m-%d %H:%M")
                    except:
                        print("Formato fecha inválido.")
                        continue
                motivo = input("Nuevo motivo (enter para no cambiar): ")
                sistema.actualizar_turno(idt, nueva_fecha if nueva_fecha else None, motivo if motivo else None)
                print("Turno actualizado.")

            elif opcion == 15:
                idt = int(input("ID turno a cancelar: "))
                sistema.eliminar_turno(idt)
                print("Turno cancelado.")

            elif opcion == 16:
                turnos = sistema.listar_turnos()
                if not turnos:
                    print("No hay turnos.")
                for t in turnos:
                    print(t)

            elif opcion == 17:
                dni_vet = input("DNI veterinario: ").strip()
                lista = sistema.listar_turnos_por_veterinario(dni_vet)
                if not lista:
                    print("No hay turnos para ese veterinario.")
                for t in lista:
                    print(t)

            elif opcion == 18:
                idm = int(input("ID mascota: "))
                lista = sistema.listar_turnos_por_mascota(idm)
                if not lista:
                    print("No hay turnos para esa mascota.")
                for t in lista:
                    print(t)

            elif opcion == 19:
                nombre = input("Nombre producto: ").strip()
                categoria = input("Categoría: ").strip()
                precio = float(input("Precio: "))
                stock = int(input("Stock: "))
                p = sistema.agregar_producto(nombre, categoria, precio, stock)
                print("Producto creado:", p)

            elif opcion == 20:
                idp = int(input("ID producto a modificar: "))
                nombre = input("Nombre (enter para no cambiar): ").strip()
                categoria = input("Categoría (enter para no cambiar): ").strip()
                precio_str = input("Precio (enter para no cambiar): ").strip()
                stock_str = input("Stock (enter para no cambiar): ").strip()
                precio = float(precio_str) if precio_str else None
                stock = int(stock_str) if stock_str else None
                sistema.actualizar_producto(idp, nombre if nombre else None, categoria if categoria else None, precio, stock)
                print("Producto actualizado.")

            elif opcion == 21:
                idp = int(input("ID producto a eliminar: "))
                sistema.eliminar_producto(idp)
                print("Producto eliminado.")

            elif opcion == 22:
                productos = sistema.listar_productos()
                if not productos:
                    print("No hay productos.")
                for p in productos:
                    print(p)

            elif opcion == 23:
                dni = input("DNI cliente: ").strip()
                idp = int(input("ID producto: "))
                cant = int(input("Cantidad: "))
                venta = sistema.registrar_venta(dni, idp, cant)
                print("Venta registrada:", venta)

            elif opcion == 24:
                ventas = sistema.listar_ventas()
                if not ventas:
                    print("No hay ventas.")
                for v in ventas:
                    print(v)

            elif opcion == 25:
                resumen = sistema.totales_por_cliente()
                if not resumen:
                    print("No hay ventas registradas.")
                for dni, info in resumen.items():
                    print(f"Cliente {info['cliente'].getNombre()} (DNI {dni}): total = ${info['total']:.2f}, cantidad ventas = {len(info['ventas'])}")

            else:
                print("Opción no reconocida.")

        except VeterinariaError as e:
            print("Error:", e)
        except Exception as e:
            print("Ocurrió un error inesperado:", e)

if __name__ == "__main__":
    main()
