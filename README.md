# Logging System with Kubernetes

## Описание проекта

Проект реализует пользовательское веб-приложение на FastAPI и развёртывание системы логирования и хранения логов в Kubernetes.

### Возможности API

Приложение поддерживает следующие эндпоинты:

- `GET /` — возвращает строку `"Welcome to the custom app"`
- `GET /status` — возвращает JSON `{"status": "ok"}`
- `POST /log` — принимает JSON `{"message": "some log"}` и записывает сообщение в лог-файл
- `GET /logs` — возвращает содержимое лог-файла

## Структура проекта

```text
logging-system/
├── app/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
├── k8s/
│   ├── configmap.yaml
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── daemonset.yaml
│   ├── cronjob.yaml
│   └── pod.yaml
├── deploy.sh
└── README.md