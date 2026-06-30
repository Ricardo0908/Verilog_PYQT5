"""
leer_voltaje.py
================
Versión simplificada de leer_mcp3008.py: solo muestra el voltaje leído
desde el FPGA (Tang Nano 20K) vía UART.

Protocolo de 5 bytes por trama:
  Byte 0 : 0xAA  (inicio)
  Byte 1-3: ASCII hex (valor ADC 0-1023, 3 dígitos)
  Byte 4 : 0x0A  (fin)

Uso:
  python leer_voltaje.py
  python leer_voltaje.py --port COM3
  python leer_voltaje.py --port /dev/ttyUSB0 --factor 2.0
"""

import serial
import serial.tools.list_ports
import argparse
import sys

FRAME_LEN   = 5
HEADER_BYTE = 0xAA
FOOTER_BYTE = 0x0A
ADC_MAX     = 1023


def detectar_puerto():
    for p in serial.tools.list_ports.comports():
        desc = (p.description or "").lower()
        if any(x in desc for x in ["uart", "usb", "serial", "ch340",
                                    "cp210", "ftdi", "prolific"]):
            return p.device
    todos = serial.tools.list_ports.comports()
    return todos[0].device if todos else None


def parsear_trama(buf):
    if len(buf) != FRAME_LEN or buf[0] != HEADER_BYTE or buf[4] != FOOTER_BYTE:
        raise ValueError(f"Trama inválida: {buf.hex()}")
    valor = int(bytes(buf[1:4]).decode("ascii"), 16)
    if valor > ADC_MAX:
        raise ValueError(f"Valor fuera de rango: {valor}")
    return valor


def leer(puerto, baud, vref, factor):
    print(f"Puerto: {puerto}  Baud: {baud}  Vref: {vref}V  Factor: {factor}")
    print("Ctrl+C para salir\n")

    with serial.Serial(puerto, baud, timeout=2) as ser:
        ser.reset_input_buffer()
        try:
            while True:
                byte = ser.read(1)
                if not byte:
                    continue
                if byte[0] != HEADER_BYTE:
                    continue

                buf = bytearray(byte)
                resto = ser.read(FRAME_LEN - 1)
                if len(resto) < FRAME_LEN - 1:
                    continue
                buf.extend(resto)

                try:
                    adc = parsear_trama(buf)
                except ValueError:
                    continue

                voltaje = ((adc * vref / ADC_MAX) * factor)*2
                print(f"\rVoltaje: {voltaje:6.3f} V   (ADC raw: {adc})", end="", flush=True)

        except KeyboardInterrupt:
            print("\n\nSesión terminada.")


def main():
    parser = argparse.ArgumentParser(description="Lee solo el voltaje desde el FPGA por UART.")
    parser.add_argument("--port", "-p", type=str, default=None)
    parser.add_argument("--baud", "-b", type=int, default=115200)
    parser.add_argument("--vref", type=float, default=3.3,
                         help="Voltaje de referencia del MCP3008 (default 3.3)")
    parser.add_argument("--factor", type=float, default=1.0,
                         help="Factor multiplicador de corrección (ej. 2.0 si hay divisor resistivo)")
    args = parser.parse_args()

    puerto = args.port or detectar_puerto()
    if puerto is None:
        print("[ERROR] No se encontró puerto serial. Especifica con --port.")
        sys.exit(1)
    if args.port is None:
        print(f"[INFO] Puerto auto-detectado: {puerto}")

    leer(puerto, args.baud, args.vref, args.factor)


if __name__ == "__main__":
    main()