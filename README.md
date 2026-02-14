# AI Multilingual Translator

A premium, real-world translation application built with Flask and Python. Translate text seamlessly between languages with a modern, high-quality experience.

## ✨ Features

- **Real Translations**: Powered by the MyMemory API for high-quality, real-world results.
- **Modern UI**: A responsive, dark-themed web interface with a focus on usability.
- **Translation History**: Persistent history saved in a local SQLite database, accessible via a sleek sidebar.
- **Rate Limiting**: Integrated API protection to prevent spam and ensure service stability.
- **Docker Ready**: Fully containerized and ready for professional deployment.
- **CLI Support**: Translate text directly from your terminal.

## 🚀 Quick Start

### Local Setup

1. **Clone and Install**:
```bash
# Install dependencies (requires Python 3.8+)
pip install -e .
```

2. **Run the Web App**:
```bash
python -m translator.web
```
Open **http://127.0.0.1:5000** in your browser.

3. **Run the CLI**:
```bash
python -m translator --text "Hello world" --target fr
```

### Docker Setup

```bash
docker build -t translator-app .
docker run -p 10000:10000 translator-app
```

## 🛠️ Technology Stack

- **Backend**: Python, Flask, Flask-Limiter, SQLite
- **Frontend**: HTML5, Vanilla CSS3 (Custom Design), JavaScript (ES6)
- **Deployment**: Gunicorn, Docker

## 📜 License

MIT License - see [LICENSE](LICENSE) for details.
