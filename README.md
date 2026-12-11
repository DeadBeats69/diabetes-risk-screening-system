# Diabetes Risk Screening System

Prototipe aplikasi web akademik Data Mining / Machine Learning untuk skrining indikator kesehatan diabetes berbasis **Decision Tree Classifier** pada dataset **BRFSS 2015** (`diabetes_binary_health_indicators_BRFSS2015.csv`).

> **Peringatan Penting:** Aplikasi ini adalah prototipe akademik, **bukan** alat diagnosis medis, **bukan** alat prediksi kejadian diabetes di masa depan, dan **bukan** pengganti konsultasi dokter atau pemeriksaan laboratorium.

## Arsitektur & Teknologi

- **ML Pipeline (`ml/`):** Python, pandas, scikit-learn (`DecisionTreeClassifier(max_depth=5, class_weight="balanced", random_state=42)`), Joblib
  - **Model Full:** 21 indikator
  - **Model Quick:** 5 indikator (`HighBP`, `GenHlth`, `BMI`, `Age`, `HighChol`)
- **Backend (`backend/`):** FastAPI, Pydantic, SQLAlchemy, Alembic, PyJWT, Argon2 (`pwdlib`), PostgreSQL / SQLite dev fallback
- **Frontend (`frontend/`):** React 18, TypeScript, Vite, Tailwind CSS v4, React Router, Recharts, Lucide React

## Cara Menjalankan Secara Lokal

### 1. Latih & Verifikasi Model ML

```powershell
backend\.venv\Scripts\python.exe ml\train_models.py
backend\.venv\Scripts\python.exe ml\evaluate_models.py
```

Artefak model disimpan ke `backend/app/ml/artifacts/`.

### 2. Jalankan Backend FastAPI

Secara default untuk pengembangan lokal cepat, backend menggunakan SQLite (`backend/diabetes_screening.db`). Untuk menggunakan PostgreSQL, salin `backend/.env.example` menjadi `backend/.env` dan sesuaikan `DATABASE_URL`.

```powershell
cd backend
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

Dokumentasi Swagger API tersedia di `http://127.0.0.1:8000/docs`.

**Akun Demo Default (Seed Otomatis):**
- **Admin:** `admin@screening-demo.org` / `Admin123!ChangeMe`
- **Staff:** `staff@screening-demo.org` / `Staff123!ChangeMe`

### 3. Jalankan Frontend React + Vite

```powershell
cd frontend
npm install
npm run dev
```

Buka `http://localhost:5173`.

## Pengujian

```powershell
# Backend ML & API tests
cd backend
.\.venv\Scripts\python.exe -m pytest -v tests

# Frontend TypeScript & Vite production build
cd ..\frontend
npm run build
```

## Docker Compose (PostgreSQL + Backend + Frontend)

```powershell
docker compose up --build
```
