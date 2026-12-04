from fastapi import FastAPI, Request
import logging
import docker  # <-- Добавили библиотеку Docker
import time

app = FastAPI()
logging.basicConfig(level=logging.INFO)

# Подключаемся к Docker (работает благодаря монтированию сокета)
try:
    client = docker.from_env()
    logging.info("Successfully connected to Docker daemon")
except Exception as e:
    logging.error(f"Failed to connect to Docker: {e}")
    client = None

def analyze_with_llm(alert_name):
    if "ServiceDown" in alert_name:
        # В реальности здесь был бы вызов LLM. Пока возвращаем действие.
        return {"action": "restart_container", "reason": "Service is down, attempting restart"}
    return {"action": "none", "reason": "No automated action defined"}

@app.post("/webhook")
async def handle_alert(request: Request):
    payload = await request.json()
    logging.info(f"Received alert: {payload}")
    
    alerts = payload.get("alerts", [])
    for alert in alerts:
        if alert.get("status") == "firing":
            alert_name = alert.get("labels", {}).get("alertname")
            # Получаем имя контейнера из лейблов (instance) или используем дефолтное
            # В нашем случае instance = 'demo-app:8000', нам нужно имя контейнера
            # Для простоты захардкодим имя, но в реальности его нужно вычислять.
            container_name = "ai-self-healing-pipeline-demo-app-1" 
            
            logging.info(f"Processing alert: {alert_name} for container: {container_name}")
            
            decision = analyze_with_llm(alert_name)
            logging.info(f"AI Decision: {decision}")
            
            # --- РЕАЛЬНОЕ САМОВОССТАНОВЛЕНИЕ ---
            if decision["action"] == "restart_container" and client:
                try:
                    container = client.containers.get(container_name)
                    logging.info(f"Restarting container {container_name}...")
                    container.restart()
                    logging.info(f"Container {container_name} restarted successfully.")
                    status_msg = f"✅ Контейнер {container_name} успешно перезапущен."
                except Exception as e:
                    logging.error(f"Failed to restart container: {e}")
                    status_msg = f"❌ Ошибка перезапуска: {e}"
            else:
                status_msg = "Автоматическое действие не требуется."
            
            # Отправка в Telegram (заглушка)
            logging.info(f"Sending to Telegram: {decision} | {status_msg}")
    
    return {"status": "processed"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)