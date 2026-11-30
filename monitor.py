```python
import threading
import time
from datetime import datetime, timezone
import requests

ENDPOINTS = [
    {"name": "API Principal", "url": "https://httpbin.org/status/200"},
    {"name": "Servicio Auth", "url": "https://httpbin.org/delay/1"},
]

WEBHOOK_URL = ""  # Opcional: pega aquí la URL de un Webhook de Discord
CHECK_INTERVAL = 30


def send_discord_alert(service_name, url, status):
    if not WEBHOOK_URL:
        return
    payload = {
        "embeds": [
            {
                "title": "🚨 Alerta de Caída de Servicio",
                "description": f"El servicio **{service_name}** no responde correctamente.",
                "color": 15158332,
                "fields": [
                    {"name": "Endpoint", "value": url, "inline": False},
                    {"name": "Estado / Error", "value": str(status), "inline": True},
                ],
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        ]
    }
    try:
        requests.post(WEBHOOK_URL, json=payload, timeout=5)
    except Exception as exc:
        print(f"[ERROR WEBHOOK] {exc}")


def check_endpoint(service):
    while True:
        start = time.time()
        timestamp = datetime.now().strftime("%H:%M:%S")
        try:
            response = requests.get(service["url"], timeout=10)
            latency = round((time.time() - start) * 1000, 2)

            if response.status_code == 200:
                print(f"[{timestamp}] ✅ {service['name']} | Status: 200 | Latencia: {latency}ms")
            else:
                print(f"[{timestamp}] ⚠️ {service['name']} | Status: {response.status_code}")
                send_discord_alert(service["name"], service["url"], response.status_code)
        except requests.RequestException as exc:
            print(f"[{timestamp}] ❌ {service['name']} | CAÍDO ({exc})")
            send_discord_alert(service["name"], service["url"], "Timeout / Connection Error")

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    print("Iniciando monitor multihilo de servicios...\n")
    for endpoint in ENDPOINTS:
        thread = threading.Thread(target=check_endpoint, args=(endpoint,), daemon=True)
        thread.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nMonitor detenido por el usuario.")
