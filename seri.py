"""
led_control.py — Control de LED en Tang Nano 20K via UART
Envía '1' para encender el LED y '0' para apagarlo.

Requisito:
    pip install pyserial
"""

import serial
import serial.tools.list_ports

# ── Configuración ─────────────────────────────────────────────────────────────
PORT      = "COM5"    # Windows: "COM3", "COM4", etc.
                      # Linux:   "/dev/ttyUSB0" o "/dev/ttyACM0"
                      # Mac:     "/dev/cu.usbserial-XXXX"
BAUD_RATE = 115200


def listar_puertos():
    """Muestra todos los puertos serie disponibles en el sistema."""
    puertos = serial.tools.list_ports.comports()
    if not puertos:
        print("  No se encontraron puertos serie.")
    for p in puertos:
        print(f"  {p.device:15} — {p.description}")


def main():
    print("=" * 45)
    print("  Control de LED — Tang Nano 20K via UART")
    print("=" * 45)
    print("\nPuertos serie disponibles:")
    listar_puertos()
    print()

    # Abre el puerto serie
    try:
        ser = serial.Serial(
            port     = PORT,
            baudrate = BAUD_RATE,
            bytesize = serial.EIGHTBITS,
            parity   = serial.PARITY_NONE,
            stopbits = serial.STOPBITS_ONE,
            timeout  = 1
        )
        print(f"Puerto abierto: {ser.name} a {BAUD_RATE} baudios\n")
    except serial.SerialException as e:
        print(f"[ERROR] No se pudo abrir {PORT}: {e}")
        print("Verifica el puerto en la variable PORT del script.")
        return

    print("Comandos:")
    print("  1  → Encender LED")
    print("  0  → Apagar LED")
    print("  q  → Salir")
    print("-" * 45)

    try:
        while True:
            cmd = input("Comando: ").strip()

            if cmd == "1":
                ser.write(b"1")
                print("  → LED ENCENDIDO")

            elif cmd == "0":
                ser.write(b"0")
                print("  → LED APAGADO")

            elif cmd.lower() == "q":
                print("Saliendo...")
                break

            else:
                print("  Comando no reconocido. Usa 1, 0 o q.")

    except KeyboardInterrupt:
        print("\nInterrumpido por el usuario.")

    finally:
        ser.close()
        print("Puerto cerrado.")


if __name__ == "__main__":
    main()