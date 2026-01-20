# Backend Repository Yapısı

Bu repository sadece **backend API** içerir. Frontend ayrı bir repository'de bulunmaktadır.

## Klasör Yapısı

```
crypto-prediction-backend/
│
├── app/                          # Ana uygulama kodu
│   ├── __init__.py
│   ├── main.py                  # FastAPI uygulama entry point
│   ├── config.py                # Uygulama konfigürasyonu
│   │
│   ├── domain/                  # Domain Layer - Business Logic
│   │   ├── entities/            # Domain entities (zengin domain modelleri)
│   │   ├── value_objects/       # Value objects (immutable değerler)
│   │   ├── interfaces/          # Repository ve service interface'leri
│   │   ├── enums.py             # Domain enum'ları
│   │   └── models/              # Domain modelleri
│   │
│   ├── application/             # Application Layer - Use Cases
│   │   ├── use_cases/           # Business use case'leri
│   │   │   ├── predictions/     # Prediction use case'leri
│   │   │   ├── training/        # Training use case'leri
│   │   │   └── models/          # Model use case'leri
│   │   └── dto/                 # Data Transfer Objects
│   │
│   ├── infrastructure/          # Infrastructure Layer - External Concerns
│   │   ├── database/            # Database implementasyonları
│   │   │   ├── repositories/   # Repository implementasyonları
│   │   │   ├── models.py        # SQLAlchemy modelleri
│   │   │   ├── base.py          # Database base
│   │   │   └── session.py       # Session yönetimi
│   │   │
│   │   ├── cache/               # Cache implementasyonları
│   │   │   └── redis_client.py
│   │   │
│   │   ├── ml/                  # Machine Learning implementasyonları
│   │   │   ├── models/          # ML model stratejileri
│   │   │   │   ├── strategies/  # Model stratejileri (XGBoost, LSTM, vb.)
│   │   │   │   ├── base_model.py
│   │   │   │   └── registry.py  # Model registry
│   │   │   ├── training/        # Training pipeline
│   │   │   │   ├── auto_training_pipeline.py
│   │   │   │   ├── model_trainer.py
│   │   │   │   └── hyperparameter_tuner.py
│   │   │   └── prediction/      # Prediction engine
│   │   │       ├── prediction_engine.py
│   │   │       ├── advanced_predictor.py
│   │   │       └── ensemble_predictor.py
│   │   │
│   │   ├── data/                # Data collection & processing
│   │   │   ├── collectors/      # Veri toplayıcılar (Binance, TradingView)
│   │   │   ├── processors/      # Veri işleyiciler
│   │   │   └── validators/      # Veri validatörleri
│   │   │
│   │   ├── services/            # Infrastructure services
│   │   │   ├── adaptive_behavior_service.py
│   │   │   └── data_collection_service.py
│   │   │
│   │   ├── backtesting/         # Backtesting engine
│   │   │   ├── backtest_engine.py
│   │   │   └── metrics.py
│   │   │
│   │   ├── utils/               # Utility fonksiyonları
│   │   │
│   │   └── di/                   # Dependency Injection
│   │       └── container.py     # DI container
│   │
│   ├── api/                      # Presentation Layer - API
│   │   ├── middleware.py        # API middleware
│   │   └── v1/                   # API v1
│   │       ├── dependencies.py  # FastAPI dependencies
│   │       └── routes/           # API route'ları
│   │           ├── predictions.py
│   │           ├── models.py
│   │           ├── training.py
│   │           └── signals.py
│   │
│   └── core/                     # Core utilities
│       ├── exceptions.py         # Custom exceptions
│       ├── logging_config.py     # Logging yapılandırması
│       └── security.py           # Security utilities
│
├── docker/                        # Docker yapılandırması
│   ├── docker-compose.yml        # Docker Compose dosyası
│   └── Dockerfile                # Backend Dockerfile
│
├── tests/                         # Testler
│   ├── unit/                     # Unit testler
│   ├── integration/              # Integration testler
│   ├── performance/              # Performance testler
│   └── conftest.py               # Pytest konfigürasyonu
│
├── scripts/                       # Yardımcı scriptler
│   └── init_db.py                # Database initialization
│
├── requirements.txt               # Python bağımlılıkları
├── requirements-dev.txt           # Development bağımlılıkları
├── pyproject.toml                 # Python proje konfigürasyonu
├── .env.example                   # Environment variables örneği
├── .gitignore                     # Git ignore kuralları
├── README.md                      # Ana dokümantasyon
├── BACKEND_SETUP.md               # Setup rehberi
└── PROJECT_STRUCTURE.md           # Bu dosya
```

## Katmanlar Arası Bağımlılık Kuralları

Clean Architecture prensiplerine göre:

```
API → Application → Domain ← Infrastructure
```

- **Domain**: Hiçbir şeye bağımlı değil (en içte)
- **Application**: Sadece Domain'e bağımlı
- **Infrastructure**: Domain ve Application'a bağımlı (interface'leri implement eder)
- **API**: Application'a bağımlı (use case'leri kullanır)

## Frontend Repository

Frontend ayrı bir repository'de bulunmaktadır:
- **Repository**: `crypto-prediction-frontend`
- **Framework**: Vue 3 + TypeScript
- **API Endpoint**: Backend API'ye bağlanır (default: `http://localhost:8000`)

Frontend repository'de backend'e referans yoktur, sadece API endpoint'leri üzerinden iletişim kurar.

## Notlar

- `frontend/` klasörü bu repository'de **yoktur** (ayrı repo'da)
- `Analiz/` klasörü proje planı için kullanılmıştır, isteğe bağlı olarak tutulabilir veya ayrı bir dokümantasyon repo'suna taşınabilir
