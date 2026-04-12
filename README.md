# 📧 Envío de Correos Masivos con Python

Script en Python para enviar correos electrónicos personalizados de forma masiva utilizando un archivo CSV como fuente de datos.

Este proyecto está diseñado para automatizar campañas simples de email (notificaciones, difusión, alertas, etc.) sin depender de herramientas externas complejas.

---

## 🚀 Características

- Envío de correos personalizados a múltiples destinatarios
- Lectura automática de archivos CSV
- Detección de encoding y delimitador del archivo
- Uso de conexión segura mediante SMTP + STARTTLS
- Personalización de mensajes por destinatario
- Manejo básico de errores en el envío

---

## 🧠 ¿Cómo funciona?

1. Se carga un archivo CSV con los destinatarios
2. El script detecta automáticamente:
   - Encoding
   - Delimitador (`,` `;` etc.)
3. Se establece conexión con un servidor SMTP
4. Se envía un correo por cada fila del CSV

---

## 📂 Estructura esperada del CSV

El archivo CSV debe contener al menos una columna con correos electrónicos.

Ejemplo:

```csv
email,nombre
usuario1@email.com,Juan
usuario2@email.com,Ana
```

⚙️ Configuración

Antes de ejecutar el script, debes configurar:

Servidor SMTP
Puerto
Usuario
Contraseña

Ejemplo típico (Gmail):
```bash
smtp_server = "smtp.gmail.com"
port = 587
sender_email = "tu_email@gmail.com"
password = "tu_password"
```

⚠️ Recomendación: usa variables de entorno en lugar de hardcodear credenciales.

🛠️ Instalación
Clona el repositorio:
```bash
git clone https://github.com/rapanuti/Envieo-de-correo-masivo.git
cd Envieo-de-correo-masivo
```

(Opcional) Crear entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\Scripts\activate     # Windows
```
Instalar dependencias (si aplica):
```bash
pip install -r requirements.txt
```

▶️ Uso

Ejecuta el script:
```bash
python main.py
```
Asegúrate de tener el CSV configurado correctamente dentro del proyecto o especificar la ruta en el script.

📌 Casos de uso
Envío de newsletters simples
Notificaciones internas
Comunicación con clientes
Automatización de campañas básicas
⚠️ Limitaciones
No está pensado para grandes volúmenes (puede ser bloqueado por el servidor SMTP)
No incluye control avanzado de errores o reintentos
No maneja colas ni paralelismo
No incluye plantillas HTML complejas

🔐 Seguridad

Evita subir credenciales al repositorio.
Puedes usar variables de entorno:
```bash
export EMAIL_USER="tu_email"
export EMAIL_PASS="tu_password"
```
📈 Posibles mejoras
Soporte para plantillas HTML
Adjuntos
Logs detallados
Retry automático
Integración con APIs (SendGrid, Mailgun, etc.)
Dockerización

🤝 Contribuciones

Las mejoras son bienvenidas. Si tienes ideas para optimizar el script o hacerlo más robusto, abre un issue o PR.

📄 Licencia

Este proyecto es de uso libre para fines educativos o personales.


