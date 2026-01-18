# PackPal

A travel packing management system built with FastAPI and Svelte.

## Quick Start

### 1. Setup
```bash
pip install -e .
```

### 2. Run Demo (Optional)
Populate the database with sample gear items:
```bash
python demo.py
```

This will create 15 sample gear items including hiking boots, camping equipment, travel accessories, and more.

### 3. Start FastAPI Backend
```bash
uvicorn packpal.app.main:app --reload
```

The API will be available at http://localhost:8000

### 4. Start Svelte Frontend
```bash
cd frontend
npm run dev
```

The frontend will be available at http://localhost:5173

## API Endpoints

- `GET /api/gear/list` - Get all gear items (sorted by creation date)

## Demo Features

The demo script (`demo.py`) includes:
- 15 diverse gear items for different trip types
- Realistic descriptions and metadata
- Automatic database setup and table creation
- Sample data spanning various travel scenarios (hiking, camping, city travel, etc.)