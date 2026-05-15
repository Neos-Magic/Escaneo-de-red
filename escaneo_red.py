import subprocess
import platform
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

activos = []

def ping(ip):
    sistema = platform.system().lower()

    if sistema == "windows":
        comando = ["ping", "-n", "1", "-w", "200", ip]
    else:
        comando = ["ping", "-c", "1", "-W", "1", ip]

    resultado = subprocess.run(
        comando,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    if resultado.returncode == 0:
        print(f"[ACTIVO] {ip}")
        activos.append(ip)

def main():
    red = "192.168.1."

    print("Escaneando red...\n")

    with ThreadPoolExecutor(max_workers=50) as executor:
        for i in range(1, 255):
            ip = red + str(i)
            executor.submit(ping, ip)

    fecha = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    archivo = f"escaneo_{fecha}.txt"

    with open(archivo, "w") as f:
        f.write("DISPOSITIVOS ACTIVOS\n")
        f.write("====================\n\n")

        for ip in activos:
            f.write(ip + "\n")

    print(f"\nEscaneo terminado.")
    print(f"Archivo guardado: {archivo}")

if __name__ == "__main__":
    main()