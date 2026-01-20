# Backend ve Frontend Ayrım Rehberi

Bu rehber, backend ve frontend'in nasıl ayrı repository'lere taşınacağını açıklar.

## Mevcut Durum

Şu anda backend ve frontend aynı repository'de:
```
CryptoPredictionSystem/
├── app/              # Backend
├── frontend/         # Frontend
└── ...
```

## Hedef Durum

İki ayrı repository:
```
crypto-prediction-backend/    # Sadece backend
crypto-prediction-frontend/   # Sadece frontend
```

## Backend Repository'ye Taşıma

### 1. Backend Klasörlerini Kopyala

Backend repository'ye taşınacaklar:
- ✅ `app/` - Tüm backend kodu
- ✅ `docker/` - Docker yapılandırması
- ✅ `tests/` - Backend testleri
- ✅ `scripts/` - Backend scriptleri
- ✅ `requirements.txt` - Python bağımlılıkları
- ✅ `requirements-dev.txt` - Dev bağımlılıkları
- ✅ `pyproject.toml` - Python proje config
- ✅ `README.md` - Backend dokümantasyonu
- ✅ `.env.example` - Environment variables
- ✅ `.gitignore` - Git ignore (frontend referansları olmadan)

### 2. Backend Repository'den Çıkarılacaklar

- ❌ `frontend/` - Frontend ayrı repo'da
- ❌ `Analiz/` - İsteğe bağlı (ayrı dokümantasyon repo'suna taşınabilir)

### 3. Backend Repository Yapısı

```
crypto-prediction-backend/
├── app/
├── docker/
├── tests/
├── scripts/
├── requirements.txt
├── requirements-dev.txt
├── pyproject.toml
├── .env.example
├── .gitignore
├── README.md
├── BACKEND_SETUP.md
└── PROJECT_STRUCTURE.md
```

## Frontend Repository'ye Taşıma

### 1. Frontend Klasörlerini Kopyala

Frontend repository'ye taşınacaklar:
- ✅ `frontend/` içindeki tüm dosyalar (root'a taşınacak)
- ✅ `package.json`, `vite.config.ts`, `tsconfig.json` vb.

### 2. Frontend Repository Yapısı

```
crypto-prediction-frontend/
├── src/
├── public/
├── index.html
├── package.json
├── vite.config.ts
├── tsconfig.json
├── .env.example
├── .gitignore
└── README.md
```

## Adım Adım Taşıma

### Backend Repository Oluşturma

1. **Yeni repository oluştur:**
   ```bash
   mkdir crypto-prediction-backend
   cd crypto-prediction-backend
   git init
   ```

2. **Backend dosyalarını kopyala:**
   ```bash
   # Mevcut repo'dan
   cp -r app/ .
   cp -r docker/ .
   cp -r tests/ .
   cp -r scripts/ .
   cp requirements.txt .
   cp requirements-dev.txt .
   cp pyproject.toml .
   cp .env.example .
   cp .gitignore .
   cp README.md .
   cp BACKEND_SETUP.md .
   cp PROJECT_STRUCTURE.md .
   ```

3. **Git'e ekle ve commit et:**
   ```bash
   git add .
   git commit -m "Initial backend repository"
   git remote add origin <backend-repo-url>
   git push -u origin main
   ```

### Frontend Repository Oluşturma

1. **Yeni repository oluştur:**
   ```bash
   mkdir crypto-prediction-frontend
   cd crypto-prediction-frontend
   git init
   ```

2. **Frontend dosyalarını kopyala:**
   ```bash
   # Mevcut repo'dan
   cp -r frontend/* .
   ```

3. **Git'e ekle ve commit et:**
   ```bash
   git add .
   git commit -m "Initial frontend repository"
   git remote add origin <frontend-repo-url>
   git push -u origin main
   ```

## Environment Variables

### Backend (.env)
```env
CORS_ORIGINS=http://localhost:5173,https://your-frontend-domain.com
DATABASE_URL=postgresql://...
REDIS_HOST=localhost
# ...
```

### Frontend (.env)
```env
VITE_API_BASE_URL=http://localhost:8000
```

## CI/CD Ayarları

Her iki repository için ayrı CI/CD pipeline'ları kurulmalı:

- **Backend**: Python testleri, Docker build, deployment
- **Frontend**: TypeScript type-check, build, deployment

## İletişim

Backend ve frontend arasındaki iletişim sadece HTTP API üzerinden olur:
- Backend: RESTful API sağlar
- Frontend: API'ye HTTP istekleri yapar

Herhangi bir kod paylaşımı yoktur.
