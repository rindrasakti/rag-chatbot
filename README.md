# Chatbot RAG (Retrieval-Augmented Generation)

Aplikasi Chatbot berbasis RAG untuk menjawab pertanyaan berdasarkan dokumen internal.

## Prasyarat System

Pastikan perangkat Anda telah terinstall:
- **Git**
- **Node.js** (v18+) & **npm**
- **Python** (v3.10+)
- **Docker** & **Docker Desktop** (harus berjalan)
- **API Keys**:
  - 9Router API Key
  - Cohere API Key

---

## Panduan Instalasi & Menjalankan Project

### 1. Clone Repository
```bash
git clone <url-repository-anda>
cd chatbot-rag
```

### 2. Konfigurasi Environment File (.env)
Salin file `.env.example` menjadi `.env` di root direktori project:

```bash
cp .env.example .env
```

Buka file `.env` dan isi API Key yang sesuai:
```env
ROUTER_BASE_URL=http://localhost:20128/v1
ROUTER_API_KEY=sk-your-9router-api-key
ROUTER_MODEL=9router/full_gratisan

COHERE_API_KEY=your-cohere-api-key
EMBED_MODEL=embed-multilingual-v3.0
EMBED_DIM=1024

QDRANT_URL=http://localhost:6333
QDRANT_COLLECTION=knowledge_base

DATABASE_URL=postgresql+psycopg://chatbot:chatbot@localhost:5432/chatbot

TOP_K=5
SCORE_THRESHOLD=0.25
CORS_ORIGINS=http://localhost:3000
```

---

### 3. Jalankan Database & Vector Store (Docker)
Pastikan Docker Desktop sudah aktif, lalu jalankan PostgreSQL dan Qdrant:

```bash
docker-compose up -d
```

---

### 4. Setup & Jalankan Backend (FastAPI)

1. Buka terminal baru dan masuk ke direktori `backend`:
   ```bash
   cd backend
   ```

2. Buat virtual environment (opsional tetapi disarankan):
   ```bash
   python -m venv venv
   # Windows (PowerShell):
   .\venv\Scripts\Activate.ps1
   # Linux/macOS:
   source venv/bin/activate
   ```

3. Install dependensi Python:
   ```bash
   pip install -r requirements.txt
   ```

4. Jalankan server FastAPI dengan Uvicorn:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```
   Backend akan berjalan di: `http://localhost:8000`

---

### 5. Setup & Jalankan Frontend (Next.js)

1. Buka terminal baru dan masuk ke direktori `frontend`:
   ```bash
   cd frontend
   ```

2. Install dependensi Node.js:
   ```bash
   npm install
   ```

3. Jalankan server pengembangan Frontend:
   ```bash
   npm run dev
   ```
   Frontend akan berjalan di: `http://localhost:3000`

---

## Pengujian Aplikasi
Buka browser dan akses `http://localhost:3000` untuk mulai menggunakan Chatbot RAG.
