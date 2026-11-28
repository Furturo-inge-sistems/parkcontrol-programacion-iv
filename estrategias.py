class EstrategiaCobro:
    def calcular(self, minutos, tarifa_hora, hora_salida):
        raise NotImplementedError

    def nombre(self):
        return "Base"

class TarifaPlana(EstrategiaCobro):
    def calcular(self, minutos, tarifa_hora, hora_salida):
        return tarifa_hora * 2

    def nombre(self):
        return "Plana"

class TarifaPorMinutos(EstrategiaCobro):
    def calcular(self, minutos, tarifa_hora, hora_salida):
        return round(minutos * tarifa_hora / 60)

    def nombre(self):
        return "Por minutos"

class TarifaNocturna(EstrategiaCobro):
    def calcular(self, minutos, tarifa_hora, hora_salida):
        valor = minutos * tarifa_hora / 60
        hora = hora_salida.hour
        if hora >= 20 or hora < 6:
            valor = valor * 1.5
        return round(valor)

    def nombre(self):
        return "Nocturna"

class TarifaConvenio(EstrategiaCobro):
    def calcular(self, minutos, tarifa_hora, hora_salida):
        return round(minutos * tarifa_hora / 60 * 0.8)

    def nombre(self):
        return "Convenio"