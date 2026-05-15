ESCÁNER DE RED LOCAL (PYTHON PING SWEEP)

Este proyecto es una herramienta ligera y eficiente desarrollada en Python para la detección de dispositivos activos dentro de una red local. Utiliza multithreading (multihilos) para realizar escaneos rápidos y es compatible tanto con entornos Windows como Linux.

CARACTERÍSTICAS:
- Escaneo Rápido: Implementa hilos para procesar múltiples direcciones IP simultáneamente.
- Detección Automática: Identifica el segmento de red local del usuario (ej. 192.168.1.0/24).
- Multiplataforma: Ajusta automáticamente los comandos de red según el Sistema Operativo.
- Reportes: Genera un archivo 'reporte_red.txt' con los resultados ordenados y con estampa de tiempo.

REQUISITOS:
- Python 3.x instalado.
- Privilegios de red (en algunos sistemas Linux se requieren permisos de superusuario para enviar paquetes ICMP).

INSTALACIÓN:
1. Clonar o descargar este repositorio/script.
2. (Opcional) Instalar dependencias si decides expandir el script:
   Comando: pip3 install -r requirements.txt

USO:
Para iniciar el escaneo, simplemente ejecuta el script principal desde tu terminal:
Comando: python3 escaneo_red.py

Al finalizar, verás en consola los dispositivos encontrados y se creará automáticamente un archivo llamado 'reporte_red.txt' en la misma carpeta.

ESTRUCTURA DEL PROYECTO:
- escaneo_red.py: Código fuente principal del escáner.
- requirements.txt: Archivo de dependencias para futuras expansiones.
- reporte_red.txt: (Generado tras el uso) Informe de los dispositivos detectados.

EJEMPLO DE REPORTE:
REPORTE DE ESCANEO DE RED
Fecha y hora: 2026-05-15 12:22:00
Segmento escaneado: 192.168.1.0/24
------------------------------
Dispositivos encontrados (3):
- 192.168.1.1
- 192.168.1.15
- 192.168.1.22

------------------------------
Desarrollado con fines educativos y de soporte técnico.
