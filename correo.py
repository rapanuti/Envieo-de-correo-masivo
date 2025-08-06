#!/usr/bin/env python3
import csv, ssl, smtplib, time, pathlib, sys
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# ── CONFIGURACIÓN SMTP ───────────────────────────────────────────────
SMTP_HOST_IP   = "192.164.0.1"            # fuerza IPv4
SMTP_HOST_NAME = "mail.correo.com"     # nombre del certificado
SMTP_PORT      = 587                         # STARTTLS
SMTP_USER      = "salida@correo.com"
SMTP_PASS      = "passaword"

# ── RUTA AL CSV ──────────────────────────────────────────────────────
BASE_DIR = pathlib.Path(r"C:\Users\Personal\Documents\correo")
CSV_PATH = BASE_DIR / "correos.csv"

# ── DESTINATARIOS EN COPIA ───────────────────────────────────────────
CC_ADDR  = "copia@gmail.com"
BCC_ADDR = "salida@correo.com"

# ── MENSAJE ──────────────────────────────────────────────────────────
SUBJECT  = "Acceso al Aula"
TEMPLATE = """\
Estimado(a) {firstname} {lastname},

Nos complace darle la bienvenida al CURSO APLICACIONES DE LA IA EN CONTEXTOS EDUCATIVOS.
Puede acceder al entorno virtual del curso mediante el siguiente enlace:


Utilice la siguiente clave de acceso:

Usuario: {username}
Contraseña: {password}
Correo electrónico: {email}

Una vez ingrese al entorno, se le solicitará cambio de clave.
¡Adelante, bienvenid@!"""

# ── LECTURA DEL CSV (detección encoding y delimitador) ───────────────
encodings = ["utf-8", "utf-8-sig", "latin1", "cp1252"]
rows = None
for enc in encodings:
    try:
        with CSV_PATH.open("r", encoding=enc, newline='') as f:
            sample = f.read(2048)
            delim = ";" if sample.count(";") > sample.count(",") else ","
            f.seek(0)
            rows = list(csv.DictReader(f, delimiter=delim))
            break
    except UnicodeDecodeError:
        continue

if not rows:
    sys.exit("❌ No pude leer el CSV. Guarda en UTF-8 o Latin-1.")

print("ℹ️ CSV leído correctamente – enviando correos…")

# ── ENVÍO ────────────────────────────────────────────────────────────
context = ssl.create_default_context()
with smtplib.SMTP(SMTP_HOST_IP, SMTP_PORT, timeout=60) as server:
    # Ajusta _host para que la verificación TLS use el nombre del certificado
    server._host = SMTP_HOST_NAME
    server.starttls(context=context)
    server.login(SMTP_USER, SMTP_PASS)

    for row in rows:
        msg = MIMEMultipart()
        msg["From"]    = SMTP_USER
        msg["To"]      = row["email"]
        msg["Cc"]      = CC_ADDR
        msg["Bcc"]     = BCC_ADDR
        msg["Subject"] = SUBJECT
        msg.attach(MIMEText(TEMPLATE.format(**row), "plain"))

        server.send_message(msg)
        print("✔ Enviado a", row["email"])
        time.sleep(2)  # ajusta si tu hosting limita envíos/hora
