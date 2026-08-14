from fastapi import FastAPI
from app.routes.issues import router as issues_router
from app.middleware.timer import timing
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.middleware("http")(timing)
app.add_middleware(
    CORSMiddleware ,
    allow_origins= ["*"] ,
    allow_credentials= True ,
    allow_headers=["*"] ,
    allow_methods=["*"] ,
)

app.include_router(issues_router)

