from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from packpal.domain.gear import gear_router

app = FastAPI()

origins = [
    "http://localhost:5173", # 왜 127.0.0.1:5173은 안되는거지
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(gear_router.router)