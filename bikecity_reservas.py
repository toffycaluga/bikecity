class ReservaInvalidaError(Exception):
    """Excepción personalizada para errores en la reserva."""
    pass


class Bicicleta:
    def __init__(self, id_bici):
        self.id_bici = id_bici
        self.disponible = True

    def __str__(self):
        estado = "Disponible" if self.disponible else "No disponible"
        return f"Bicicleta {self.id_bici} - {estado}"


class Reserva:
    def __init__(self, bicicleta, cliente, horas):
        if not bicicleta.disponible:
            raise ReservaInvalidaError("La bicicleta no está disponible.")
        if horas <= 0:
            raise ValueError("La duración de la reserva debe ser mayor a 0.")

        self.bicicleta = bicicleta
        self.cliente = cliente
        self.horas = horas
        self.costo_total = self.calcular_costo()

        bicicleta.disponible = False  # Marcar como no disponible

    def calcular_costo(self):
        tarifa_por_hora = 1500
        return self.horas * tarifa_por_hora

    def __str__(self):
        return f"{self.cliente} reservó {self.bicicleta.id_bici} por {self.horas}h. Total: ${self.costo_total}"


# Simulación
bicis = [Bicicleta(i) for i in range(1, 4)]

try:
    print(bicis[0])
    reserva1 = Reserva(bicis[0], "Toffy", 2)
    print(reserva1)
    print(bicis[0])

    reserva2 = Reserva(bicis[0], "Laura", 1)  # Provoca error

except ReservaInvalidaError as e:
    print("Error de reserva:", e)

except ValueError as ve:
    print("Error de valor:", ve)

except Exception as ex:
    print("Otro error:", ex)

finally:
    print("Fin del proceso. Gracias por usar BIKECITY.")
