# Backend Repository Setup Guide

Bu repository sadece **backend API** içerir. Frontend ayrı bir repository'de bulunmaktadır.

## Repository Yapısı

```
crypto-prediction-backend/
├── app/                    # Ana uygulama kodu
│   ├── domain/            # Domain layer
│   ├── application/       # Application layer (use cases)
│   ├── infrastructure/    # Infrastructure layer
│   └── api/              # API layer
├── docker/                # Docker yapılandırması
├── tests/                 # Testler
├── scripts/               # Yardımcı scriptler
├── requirements.txt       # Python bağımlılıkları
├── .env.example          # Environment variables örneği
└── README.md             # Ana dokümantasyon
```

## Frontend Repository

Frontend ayrı bir repository'de bulunmaktadır:
- Repository: `crypto-prediction-frontend`
- Framework: Vue 3 + TypeScript
- API Endpoint: Backend API'ye bağlanır (default: http://localhost:8000)

## Development Workflow

1. **Backend'i başlatın:**
   ```bash
   docker-compose -f docker/docker-compose.yml up -d
   # veya
   python -m app.main
   ```

2. **Frontend'i ayrı repository'den başlatın:**
   ```bash
   cd ../crypto-prediction-frontend
   npm install
   npm run dev
   ```

3. **API dokümantasyonuna erişin:**
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## CORS Yapılandırması

Backend, frontend domain'lerini `CORS_ORIGINS` environment variable ile kontrol eder.

Development için `.env` dosyasında:
```env
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
```

Production için:
```env
CORS_ORIGINS=https://your-frontend-domain.com
```

## API Integration

Frontend, backend API'ye şu endpoint'ler üzerinden bağlanır:

- Base URL: `http://localhost:8000` (development)
- API Prefix: `/api/v1`
- Full endpoints:
  - `POST /api/v1/predict`
  - `GET /api/v1/predictions`
  - `GET /api/v1/models`
  - `POST /api/v1/train`
  - `GET /api/v1/signals`

Frontend repository'de `VITE_API_BASE_URL` environment variable'ı ile backend URL'i ayarlanır.
