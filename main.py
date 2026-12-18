from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse

app = FastAPI(title="Testing lab 10")


@app.get("/")
def root():
    return FileResponse("public/index.html")


@app.get("/hello", status_code=201)
def hello():
    return JSONResponse(content={"message": "Hello world!"}, status_code=201)


@app.get("/about")
def about():
    return {"message": "О сайте", "author": "Дерябин А.В.", "group": "41.1"}


@app.get("/users/{user_id}")
def user_by_id(user_id: int):
    return {"user_id": user_id}


@app.get("/users")
def get_user(name: str, age: int):
    return {"user_name": name, "user_age": age}


@app.get("/sum")
def summa(a: int, b: int):
    return {"result": a - b}
