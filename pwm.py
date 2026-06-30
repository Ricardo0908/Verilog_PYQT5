"""
pwm_control.py — Control de duty cycle PWM en Tang Nano 20K via UART
Envía valores de 0 a 100 como string "DDD\n" (3 dígitos + newline)

Ejemplos:
    0   → "000\n"  → PWM apagado
    50  → "050\n"  → 50% duty cycle
    100 → "100\n"  → PWM siempre activo

Requisito:
    pip install pyserial
"""

import serial
import serial.tools.list_ports
import time

# ── Configuración ─────────────────────────────────────────────────────────────
PORT      = "COM5"       # Windows: "COM3" | Linux: "/dev/ttyUSB0" | Mac: "/dev/cu.usbserial-XXXX"
BAUD_RATE = 115200


def listar_puertos():
    puertos = serial.tools.list_ports.comports()
    if not puertos:
        print("  No se encontraron puertos serie.")
    for p in puertos:
        print(f"  {p.device:20} — {p.description}")


def enviar_duty(ser: serial.Serial, valor: int) -> None:
    """Envía el duty cycle como string de 3 dígitos + newline."""
    valor = max(0, min(100, int(valor)))   # clamp 0–100
    comando = f"{valor:03d}\n"             # ej: "075\n"
    ser.write(comando.encode("ascii"))
    print(f"  → Enviado: '{comando.strip()}' ({valor}% duty cycle)")


def demo_rampa(ser: serial.Serial) -> None:
    """Sube de 0 a 100 y baja de 100 a 0 en pasos de 5%."""
    print("\n[Demo] Rampa 0→100→0 en pasos de 5% (0.2 s por paso)")
    for v in list(range(0, 101, 5)) + list(range(100, -1, -5)):
        enviar_duty(ser, v)
        time.sleep(0.2)
    print("[Demo] Rampa completada\n")


def main():
    print("=" * 48)
    print("  Control de PWM — Tang Nano 20K via UART")
    print("=" * 48)
    print("\nPuertos serie disponibles:")
    listar_puertos()
    print()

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
        return

    print("Comandos:")
    print("  0–100  → Ajusta duty cycle (ej: 75 → 75%)")
    print("  r      → Demo rampa 0→100→0")
    print("  q      → Salir")
    print("-" * 48)

    try:
        while True:
            cmd = input("Duty cycle: ").strip().lower()

            if cmd == "q":
                enviar_duty(ser, 0)   # apagar PWM al salir
                print("Saliendo...")
                break

            elif cmd == "r":
                demo_rampa(ser)

            else:
                try:
                    valor = int(cmd)
                    if 0 <= valor <= 100:
                        enviar_duty(ser, valor)
                    else:
                        print("  [!] Valor fuera de rango. Usa 0–100.")
                except ValueError:
                    print("  [!] Comando no reconocido. Usa un número 0–100, 'r' o 'q'.")

    except KeyboardInterrupt:
        enviar_duty(ser, 0)
        print("\nInterrumpido — PWM apagado.")

    finally:
        ser.close()
        print("Puerto cerrado.")


if __name__ == "__main__":
    main()