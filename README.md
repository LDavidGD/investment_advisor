# Invest Consultor Microagent

Conversational microagent for investment advisory.  
Provides basic advice, stock asset analysis, portfolio suggestions, and (simulated) order execution using Hugging Face's `google/flan-t5-base`.

## Features
- Conversational Q&A for investments
- Basic asset and portfolio analysis
- Simulated order execution
- REST API (FastAPI)
- Containerized with Docker
- Auto-published to Docker Hub via GitHub Actions

## Usage

### Local
```bash
pip install -r requirements.txt
python main.py
# API at http://localhost:8000
```

### Docker
```bash
docker build -t luis03david/invest-consultor .
docker run -p 8000:8000 luis03david/invest-consultor
```

### API Example
```bash
curl -X POST "http://localhost:8000/ask" -H "Content-Type: application/json" -d '{"question": "Suggest a stock for technology sector"}'
```

## GitHub Actions & Docker Hub

Every push to `main` builds the image and pushes to [Docker Hub](https://hub.docker.com/r/luis03david/invest-consultor).

---
