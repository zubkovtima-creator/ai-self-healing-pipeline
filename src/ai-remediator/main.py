from fastapi import FastAPI, Request
import logging
import json

app = FastAPI()
logging.basicConfig(level=logging.INFO)

# Заглушка вместо реального вызова LLM
def analyze_with_llm(alert_name, logs):
    if "ServiceDown" in alert_name:
        return {"action": "restart_pod", "reason": "Service is down, attempting restart"}
    return {"action": "none", "reason": "No automated action defined"}

@app.post("/webhook")
async def handle_alert(request: Request):
    payload = await request.json()
    logging.info(f"Received alert: {payload}")
    
    # Простейший парсинг алерта
    alerts = payload.get("alerts", [])
    for alert in alerts:
        if alert.get("status") == "firing":
            alert_name = alert.get("labels", {}).get("alertname")
            logging.info(f"Processing alert: {alert_name}")
            
            # Сбор логов (заглушка)
            logs = "Sample log line 1\nSample log line 2"
            
            # Анализ
            decision = analyze_with_llm(alert_name, logs)
            logging.info(f"AI Decision: {decision}")
            
            # Отправка в Telegram (заглушка)
            logging.info(f"Sending to Telegram: {decision}")
    
    return {"status": "processed"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)