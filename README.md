# Crypto Prediction System - Backend API

Kripto para piyasalarında otomatik sinyal tahmini ve trading yapabilen, çoklu makine öğrenimi modelleri kullanan RESTful API backend servisi.

## Özellikler

- **Clean Architecture**: Domain-driven design ile katmanlı mimari
- **Çoklu ML Modelleri**: LSTM, XGBoost, Random Forest, LightGBM, Prophet
- **Ensemble Tahmin**: Çoklu model tahminlerini birleştiren sistem
- **Adaptif Davranış**: Model performansına göre otomatik ağırlık ayarlama
- **Otomatik Eğitim Pipeline**: Veri işleme, model eğitimi ve deployment otomasyonu
- **RESTful API**: FastAPI ile modern, dokümantasyonlu API
- **Docker Support**: Kolay deployment için Docker Compose

## Teknoloji Stack

- **Framework**: FastAPI, Python 3.11+
- **Database**: PostgreSQL 15+
- **Cache**: Redis 7+
- **ML Libraries**: TensorFlow, XGBoost, LightGBM, Scikit-learn, Prophet
- **ORM**: SQLAlchemy 2.0
- **Architecture**: Clean Architecture (Domain, Application, Infrastructure, API layers)

## Proje Yapısı

```
app/
├── domain/              # Domain layer - Business logic
│   ├── entities/        # Domain entities
│   ├── value_objects/  # Value objects
│   └── interfaces/     # Repository and service interfaces
│
├── application/         # Application layer - Use cases
│   ├── use_cases/      # Business use cases
│   └── dto/            # Data Transfer Objects
│
├── infrastructure/      # Infrastructure layer
│   ├── database/       # Database repositories
│   ├── cache/          # Redis cache
│   ├── ml/             # ML implementations
│   │   ├── models/     # Model strategies
│   │   ├── training/   # Training pipeline
│   │   └── prediction/ # Prediction engine
│   ├── data/           # Data collection & processing
│   ├── services/       # Infrastructure services
│   └── di/             # Dependency Injection
│
└── api/                # Presentation layer
    └── v1/             # API v1 routes
```

## Kurulum

### Gereksinimler

- Python 3.11+
- Docker ve Docker Compose (önerilen)
- PostgreSQL 15+
- Redis 7+

### Docker ile Kurulum (Önerilen)

1. **Repository'yi klonlayın:**
```bash
git clone <repository-url>
cd crypto-prediction-backend
```

2. **Environment değişkenlerini ayarlayın:**
```bash
cp .env.example .env
# .env dosyasını düzenleyin
```

3. **Docker Compose ile başlatın:**
```bash
docker-compose -f docker/docker-compose.yml up -d
```

Backend API `http://localhost:8000` adresinde çalışacaktır.

### Manuel Kurulum

1. **Virtual environment oluşturun:**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

2. **Bağımlılıkları yükleyin:**
```bash
pip install -r requirements.txt
```

3. **Environment değişkenlerini ayarlayın:**
```bash
cp .env.example .env
# .env dosyasını düzenleyin
```

4. **PostgreSQL ve Redis'i başlatın**

5. **Veritabanını başlatın:**
```bash
python scripts/init_db.py
```

6. **Uygulamayı çalıştırın:**
```bash
python -m app.main
# veya
uvicorn app.main:app --reload
```

## API Dokümantasyonu

Uygulama çalıştıktan sonra:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## API Endpoints

### Health Check
- `GET /` - Root endpoint
- `GET /health` - Health check

### Predictions
- `POST /api/v1/predict` - Tahmin oluştur
- `GET /api/v1/predictions` - Tahmin geçmişi

### Models
- `GET /api/v1/models` - Aktif modelleri listele
- `POST /api/v1/models/{model_id}/deploy` - Model deploy et

### Training
- `POST /api/v1/train` - Model eğit

### Signals
- `GET /api/v1/signals` - Sinyalleri getir

## Environment Variables

`.env` dosyasında aşağıdaki değişkenleri ayarlayın:

```env
# Application
APP_NAME=Crypto Prediction System
APP_VERSION=2.0.0
DEBUG=false
ENVIRONMENT=production

# API
API_V1_PREFIX=/api/v1
CORS_ORIGINS=http://localhost:5173,https://your-frontend-domain.com

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/crypto_prediction
DB_POOL_SIZE=10
DB_MAX_OVERFLOW=20

# Redis
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0

# External APIs
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
BINANCE_TESTNET=true

# Model Configuration
MODEL_STORAGE_PATH=./models
MODEL_CACHE_TTL=3600
MAX_MODEL_VERSIONS=10

# Feature Flags
ENABLE_ADAPTIVE_BEHAVIOR=true
ENABLE_AUTO_TRAINING=true
ENABLE_MODEL_CACHING=true
```

## CORS Yapılandırması

Production ortamında `CORS_ORIGINS` environment variable'ını frontend domain'inize göre ayarlayın:

```env
CORS_ORIGINS=https://your-frontend-domain.com,https://www.your-frontend-domain.com
```

Development için:
```env
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
```

## Geliştirme

### Test Çalıştırma

```bash
pytest tests/
pytest tests/ --cov=app --cov-report=html
```

### Code Formatting

```bash
black app/
isort app/
```

### Type Checking

```bash
mypy app/
```

## Production Deployment

### Docker ile Deployment

```bash
docker-compose -f docker/docker-compose.yml up -d
```

### Environment Variables

Production ortamında mutlaka ayarlanması gerekenler:

- `ENVIRONMENT=production`
- `DEBUG=false`
- `CORS_ORIGINS` - Frontend domain'leri
- `DATABASE_URL` - Production database
- `REDIS_HOST` ve `REDIS_PORT` - Production Redis
- `BINANCE_API_KEY` ve `BINANCE_API_SECRET` - Production API keys

## Lisans

MIT License
