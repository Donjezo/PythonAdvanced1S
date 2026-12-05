from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message":"Hello Wordld"}


@app.get("/items/")

def read_items():
    return{"items":["items1" ,"item2","item3"]}