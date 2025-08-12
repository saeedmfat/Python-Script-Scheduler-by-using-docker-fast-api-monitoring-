# 🐍⏱️ Python Script Scheduler in Container

[![GitHub last commit](https://img.shields.io/github/last-commit/saeedmfat/Python-Script-Scheduler-by-using-docker-fast-api-monitoring-)](https://github.com/saeedmfat/Python-Script-Scheduler-by-using-docker-fast-api-monitoring-/commits/main)
[![GitHub stars](https://img.shields.io/github/stars/saeedmfat/Python-Script-Scheduler-by-using-docker-fast-api-monitoring-?style=social)](https://github.com/saeedmfat/Python-Script-Scheduler-by-using-docker-fast-api-monitoring-/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/saeedmfat/Python-Script-Scheduler-by-using-docker-fast-api-monitoring-)](https://github.com/saeedmfat/Python-Script-Scheduler-by-using-docker-fast-api-monitoring-/issues)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Open Source Love](https://badges.frapsoft.com/os/v2/open-source.svg?v=103)](https://github.com/saeedmfat/Python-Script-Scheduler-by-using-docker-fast-api-monitoring-)

A production-ready containerized solution for scheduling Python scripts with health monitoring and logging.

```mermaid
graph TD
    A[User] -->|Schedule Job| B(Docker Container)
    B --> C{APScheduler}
    C -->|Interval| D[Log Cleaner]
    C -->|Cron| E[Other Scripts]
    B --> F[Health API]
    F -->|/health| G[Prometheus]
    G --> H[Grafana Dashboard]
```

## ✨ Features

- 🐳 Containerized Python script scheduling
- ⚡ Interval or cron-style job triggers
- 📊 Built-in health monitoring endpoint
- 📝 Structured logging with rotation
- 🔄 Automatic recovery with restart policies
- 📈 Optional Prometheus/Grafana monitoring

## 🚀 Quick Start

### Prerequisites
- Docker 20.10+
- Docker Compose 2.0+

```bash
# Clone the repository
git clone https://github.com/saeedmfat/Python-Script-Scheduler-by-using-docker-fast-api-monitoring-.git
cd Python-Script-Scheduler-by-using-docker-fast-api-monitoring-

# Start services
docker-compose up -d

# Check logs
docker-compose logs -f scheduler
```

## 🛠️ Configuration

Environment variables in `.env` or `docker-compose.yml`:

| Variable            | Default   | Description                          |
|---------------------|-----------|--------------------------------------|
| `LOG_LEVEL`         | `INFO`    | Logging level (DEBUG, INFO, WARNING) |
| `MAX_WORKERS`       | `3`       | Maximum parallel jobs                |
| `DAYS_TO_KEEP`      | `7`       | Days to keep log files               |
| `LOG_DIR`           | `./logs`  | Directory for log files              |

## 📂 Project Structure

```
python-script-scheduler/
├── src/
│   ├── scheduler.py       # Core scheduling logic
│   ├── log_cleaner.py     # Example scheduled job
│   ├── health.py          # Health check endpoints
│   └── main.py            # Application entrypoint
├── config/
│   └── settings.py        # Configuration management
├── tests/
│   └── test_scheduler.py  # Test cases
├── docker-compose.yml     # Production deployment
├── Dockerfile             # Container build
└── requirements.txt       # Python dependencies
```

## 🤝 Contributing

We welcome contributions! Please follow these steps:
1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🌐 Endpoints

- `GET /health` - Application health status
- `GET /ready` - Readiness check

## 🛡️ License

Distributed under the MIT License. See `LICENSE` for more information.

---

[![Built with Python](https://img.shields.io/badge/Built%20with-Python%203.12-%233776AB?logo=python)](https://www.python.org/)
[![Powered by FastAPI](https://img.shields.io/badge/Powered%20by-FastAPI-%230099FF?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Uses APScheduler](https://img.shields.io/badge/Uses-APScheduler-%23000000)](https://apscheduler.readthedocs.io/)
[![Containerized with Docker](https://img.shields.io/badge/Containerized%20with-Docker-%232496ED?logo=docker)](https://www.docker.com/)


