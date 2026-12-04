# 🚀 AI-Ops Self-Healing Observability Pipeline

![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)

## 📖 О проекте
Этот проект демонстрирует сквозной пайплайн **Observability → Alerting → AI Remediation**. 
Система собирает метрики с приложения, фиксирует аномалии (например, падение сервиса), отправляет алерт, который перехватывает AI-агент. Агент анализирует контекст (в данном случае имитирует логику LLM) и принимает решение о самовосстановлении (Self-Healing), отправляя отчет в Telegram.

## 🏗 Архитектура

```text
+------------------+      +-------------------+      +-------------------+
|  Target Apps     | ---> |  Prometheus       | ---> | Alertmanager      |
|  (demo-app)      |      |  (Сбор метрик)    |      | (Фиксация алертов)|
+------------------+      +-------------------+      +-------------------+
                                                                 |
                                                          Webhook (POST)
                                                                 v
+------------------+      +-------------------+      +-------------------+

🚀 Quick Start (Запуск)
Для запуска проекта вам понадобится Docker и Docker Compose.

Клонируйте репозиторий:

bash
git clone https://github.com/zubkovtima-creator/ai-self-healing-pipeline.git
cd ai-self-healing-pipeline
Запустите сборку и запуск контейнеров в фоновом режиме:

bash
docker compose up --build -d
(Если в вашей системе Docker требуется установка прав на конфиги, выполните chmod -R 644 prometheus/* перед запуском).

Проверьте статус (все 4 сервиса должны быть Up):

bash
docker compose ps

🧪 Демонстрация (Симуляция аварии)
Чтобы проверить, как работает Self-Healing, «убьем» приложение-мишень и посмотрим, как система отреагирует.

Остановите контейнер с приложением (в отдельном терминале):

bash
docker kill ai-self-healing-pipeline-demo-app-1
Смотрите логи AI-агента (в основном терминале):

bash
docker compose logs -f ai-remediator

### 📸 Скриншоты работы

**1. Все сервисы запущены:**

![Services Up](images/services-up.png)

**2. AI-агент обрабатывает инцидент:**

![AI Remediation Logs](images/ai-remediation-logs.png)

В логах видна цепочка:
* `Received alert` — получен алерт от Alertmanager.
* `Processing alert: ServiceDown` — распознан тип проблемы.
* `AI Decision` — агент принял решение о перезапуске (`restart_pod`).
* `Sending to Telegram` — сформирован отчет.

🛠 Технологический стек

Python / FastAPI — для приложения-мишени и AI-агента.

Prometheus — для сбора метрик и алертинга.

Alertmanager — для маршрутизации уведомлений.

Docker & Docker Compose — для контейнеризации и запуска.
| Telegram Notifier| <--- | AI Remediation    | <--- | FastAPI Remediation|
| (Отчет и статус) |      | Engine (LLM)      |      | Handler (Webhook) |
+------------------+      +-------------------+      +-------------------+
