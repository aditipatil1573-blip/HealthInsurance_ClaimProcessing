from fastapi import FastAPI
from api.routes import router

app = FastAPI(
    title="Health Insurance Claim AI"
)

app.include_router(router)