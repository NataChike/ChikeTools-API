from fastapi import FastAPI
from app.routes import contact
from fastapi.middleware.cors import CORSMiddleware

# プロジェクト名
app = FastAPI(title="ChikeToolsAPI")

# ルーターを登録
app.include_router(contact.router)

# API呼び出し元のサーバ
origins = [
    "http://localhost:5173",  # React開発サーバー
]

# CORS用ミドルウェア
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)