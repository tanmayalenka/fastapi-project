from fastapi import FastAPI

from app.routers import auth, products, users

app = FastAPI(
    title="Product Management API",
    description="REST API using FastAPI, PostgreSQL and JWT",
    version="1.0.0",
)


app.include_router(auth.router)
app.include_router(users.router)
app.include_router(products.router)


@app.get("/")
def home():

    return {"message": "Welcome to Product Management API", "status": "success"}


@app.get("/health")
def health_check():

    return {"status": "healthy"}
