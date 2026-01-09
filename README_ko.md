# PackPal

PackPal은 장비 및 관련 작업을 관리하기 위한 패키지입니다.

## 기술 스택

- **백엔드**: FastAPI, SQLAlchemy, Alembic
- **프론트엔드**: Svelte
- **데이터베이스**: SQLAlchemy ORM

## 시작하기

### 1. 설치

프로젝트 루트 디렉토리에서 다음 명령어를 실행하여 패키지를 설치합니다:

```bash
pip install -e .
```

### 2. FastAPI 백엔드 실행

FastAPI 서버를 개발 모드로 실행합니다:

```bash
uvicorn packpal.app.main:app --reload
```

서버는 기본적으로 `http://localhost:8000`에서 실행됩니다.

### 3. Svelte 프론트엔드 실행

프론트엔드 디렉토리로 이동하여 개발 서버를 실행합니다:

```bash
cd frontend
npm run dev
```

## 프로젝트 구조

```
packpal/
├── packpal/           # 백엔드 소스 코드
│   ├── app/          # FastAPI 애플리케이션
│   └── domain/       # 도메인 로직 (gear 등)
├── frontend/         # Svelte 프론트엔드
├── migrations/       # Alembic 데이터베이스 마이그레이션
├── scripts/          # 유틸리티 스크립트
└── pyproject.toml    # 프로젝트 설정
```

## 라이센스

MIT
