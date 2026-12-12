from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello, FastAPI!"}


@app.get("/users/{user_id}")
async def echo(user_id: int):
    return {"message": f"Hello, User {user_id}"}
