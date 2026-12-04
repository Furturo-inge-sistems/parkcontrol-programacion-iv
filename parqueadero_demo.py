"""parqueadero_demo.py - SOLO PARA PROBAR LAS PANTALLAS.

Simula el Parqueadero del Integrante 2 en memoria (sin JSON), siguiendo el
contrato descrito al inicio de interfaz.py. Se puede borrar cuando exista
parqueadero.py real.
"""
from datetime import datetime, timedelta

from modelos import Automovil, Motocicleta, Celda, Registro
from estrategias import TarifaPorMinutos


class Parqueadero:
    def __init__(self):
        self.__celdas = [Celda(1, "A", "Automovil"), Celda(2, "A", "Automovil"),
                         Celda(3, "A", "Automovil"), Celda(4, "M", "Motocicleta"),
                         Celda(5, "M", "Motocicleta"), Celda(6, "M", "Motocicleta")]
        self.__activos = []
        self.__historial = []
        self.__tarifas = {"Automovil": 3000, "Motocicleta": 1500}
        self.__politica = TarifaPorMinutos()
        self.__ticket = 1

    def cargar(self):
        print("[demo] cargar()")

    def guardar(self):
        print("[demo] guardar()")

    def get_celdas(self):
        return self.__celdas

    def get_tarifas(self):
        return dict(self.__tarifas)

    def get_politica(self):
        return self.__politica

    def get_historial(self):
        return self.__historial

    def cambiar_politica(self, estrategia):
        self.__politica = estrategia

    def editar_tarifa(self, tipo, valor):
        if tipo in self.__tarifas and valor > 0:
            self.__tarifas[tipo] = valor
            return True, valor
        return False, "Tarifa no valida"

    def ingresos_del_dia(self):
        hoy = datetime.now().date()
        return sum(r.get_monto() for r in self.__historial
                   if r.get_hora_salida().date() == hoy)

    def registrar_entrada(self, placa, tipo):
        if any(r.get_placa() == placa for r in self.__activos):
            return False, "La placa {} ya está dentro del parqueadero.".format(placa)
        for c in self.__celdas:
            if c.acepta(tipo) and c.esta_libre():
                c.ocupar(placa)
                r = Registro(self.__ticket, placa, tipo, c.get_id(), datetime.now())
                self.__ticket += 1
                self.__activos.append(r)
                return True, r
        return False, "Parqueadero lleno: no hay celdas libres para {}.".format(tipo)

    def buscar_activo(self, texto):
        for r in self.__activos:
            if r.get_placa() == texto or str(r.get_numero_ticket()) == texto:
                return r
        return None

    def __vehiculo(self, r):
        v = Automovil(r.get_placa()) if r.get_tipo() == "Automovil" else Motocicleta(r.get_placa())
        return v

    def calcular_cobro(self, r):
        v = self.__vehiculo(r)
        v.set_hora_entrada(r.get_hora_entrada())
        ahora = datetime.now()
        minutos = v.minutos_hasta(ahora)
        return minutos, v.calcular_tarifa(minutos, self.__politica, ahora)

    def registrar_salida(self, r):
        minutos, monto = self.calcular_cobro(r)
        r.cerrar(datetime.now(), monto)
        for c in self.__celdas:
            if c.get_id() == r.get_celda():
                c.liberar()
        self.__activos.remove(r)
        self.__historial.append(r)
        return True, r

    def agregar_celda(self, zona):
        tipo = "Automovil" if zona == "A" else "Motocicleta"
        c = Celda(len(self.__celdas) + 1, zona, tipo)
        self.__celdas.append(c)
        return True, c

    def desactivar_celda(self, id_celda):
        for c in self.__celdas:
            if c.get_id() == id_celda:
                if c.desactivar():
                    return True, c
                return False, "No se puede desactivar una celda ocupada."
        return False, "La celda {} no existe.".format(id_celda)
