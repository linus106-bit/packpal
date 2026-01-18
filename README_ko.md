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

### 2. 데모 실행 (선택 사항)

샘플 장비 데이터로 데이터베이스를 채웁니다:

```bash
python demo.py
```

등산화, 캠핑 장비, 여행 액세서리 등 15개의 샘플 장비 아이템이 생성됩니다.

### 3. FastAPI 백엔드 실행

FastAPI 서버를 개발 모드로 실행합니다:

```bash
uvicorn packpal.app.main:app --reload
```

서버는 기본적으로 `http://localhost:8000`에서 실행됩니다.

### 4. Svelte 프론트엔드 실행

프론트엔드 디렉토리로 이동하여 개발 서버를 실행합니다:

```bash
cd frontend
npm run dev
```

프론트엔드는 `http://localhost:5173`에서 실행됩니다.

## API 엔드포인트

- `GET /api/gear/list` - 모든 장비 아이템 조회 (생성일 기준 내림차순 정렬)

## 데모 기능

데모 스크립트(`demo.py`)는 다음을 포함합니다:
- 다양한 여행 유형을 위한 15개의 장비 아이템
- 실제적인 설명과 메타데이터
- 자동 데이터베이스 설정 및 테이블 생성
- 다양한 여행 시나리오(등산, 캠핑, 도시 여행 등)를 포함한 샘플 데이터

## 프로젝트 구조

```
packpal/
├── packpal/           # 백엔드 소스 코드
│   ├── app/          # FastAPI 애플리케이션
│   └── domain/       # 도메인 로직 (gear 등)
├── frontend/         # Svelte 프론트엔드
├── migrations/       # Alembic 데이터베이스 마이그레이션
├── scripts/          # 유틸리티 스크립트
├── demo.py           # 데모 데이터 생성 스크립트
└── pyproject.toml    # 프로젝트 설정
```

## 라이센스

MIT
