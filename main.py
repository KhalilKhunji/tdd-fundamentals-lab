from fastapi import FastAPI

app = FastAPI()


@app.get("/add/")
def addition(a:int, b:int):
    result = a + b
    return {"result": result}
    
@app.get("/subtract/")
def addition(a:int, b:int):
    result = a - b
    return {"result": result}

@app.get("/multiply/")
def addition(a:int, b:int):
    result = a * b
    return {"result": result}

@app.get("/divide/")
def addition(a:int, b:int):
    result = a / b
    return {"result": result}