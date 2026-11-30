# ⚡ Multithread API & Uptime Monitor

Herramienta CLI en Python que monitorea múltiples endpoints en paralelo usando `threading`, mide latencia de respuesta y envía alertas por Webhook de Discord ante fallos.

## 🛠️ Tecnologías
- Python 3.10+
- `requests` & `threading`
- Discord Webhooks API

## 📋 Uso
1. Edita la lista `ENDPOINTS` y opcionalmente `WEBHOOK_URL` dentro de `monitor.py`.
2. Instala dependencias y ejecuta:
```bash
pip install requests
python monitor.py
