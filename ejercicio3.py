import time
import random   # IMPORTANTE: para simular pérdida de paquetes

class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.conexiones = []
        self.buffer = []  # Buffer (cola de mensajes)

    def agregar_conexion(self, nodo):
        if nodo not in self.conexiones:
            self.conexiones.append(nodo)

    def eliminar_conexion(self, nodo):
        if nodo in self.conexiones:
            self.conexiones.remove(nodo)

    def enviar_mensaje(self, mensaje):
        print(f"{self.nombre} envía: {mensaje}")
        for conexion in self.conexiones:
            
            # Simulación de pérdida de paquetes (30% probabilidad)
            if random.random() < 0.3:
                print(f" Paquete perdido hacia {conexion.nombre}")
            else:
                conexion.recibir_mensaje(mensaje)

    def recibir_mensaje(self, mensaje):
        print(f"{self.nombre} recibe (se guarda en buffer): {mensaje}")
        self.buffer.append(mensaje)

        # Simulación de congestión (si hay muchos mensajes en buffer)
        if len(self.buffer) > 3:
            print(f"Buffer congestionado en {self.nombre} ({len(self.buffer)} mensajes)")

    def procesar_buffer(self):
        print(f"\n{self.nombre} procesando buffer...")

        while self.buffer:
            mensaje = self.buffer.pop(0)  # FIFO (cola)
            print(f"{self.nombre} procesa: {mensaje}")
            time.sleep(1)



servidor = Nodo("Servidor")
cliente1 = Nodo("Cliente 1")
cliente2 = Nodo("Cliente 2")
cliente3 = Nodo("Cliente 3")

# Conexiones
servidor.agregar_conexion(cliente1)
servidor.agregar_conexion(cliente2)
servidor.agregar_conexion(cliente3)

cliente1.agregar_conexion(servidor)
cliente2.agregar_conexion(servidor)
cliente3.agregar_conexion(servidor)

# SIMULACIÓN

print("=== Comunicación inicial ===")
servidor.enviar_mensaje("Hola clientes!")

time.sleep(2)

# Procesar buffers
cliente1.procesar_buffer()
cliente2.procesar_buffer()
cliente3.procesar_buffer()

time.sleep(2)

print("\nSimulando desconexión y reconexión dinámica...\n")

# Desconectar cliente 2
servidor.eliminar_conexion(cliente2)
cliente2.eliminar_conexion(servidor)

print("=== Después de desconectar Cliente 2 ===")
servidor.enviar_mensaje("¿Quién sigue conectado?")

time.sleep(2)

cliente1.procesar_buffer()
cliente2.procesar_buffer()
cliente3.procesar_buffer()

# Reconectar cliente 2
servidor.agregar_conexion(cliente2)
cliente2.agregar_conexion(servidor)

print("\n=== Después de reconectar Cliente 2 ===")
servidor.enviar_mensaje("¡Hola de nuevo a todos!")

time.sleep(2)

cliente1.procesar_buffer()
cliente2.procesar_buffer()
cliente3.procesar_buffer()