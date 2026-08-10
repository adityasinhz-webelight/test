from fastapi import FastAPI

app = FastAPI(title="Test API", version="1.0.0")

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/check")
async def check_func():
    print("a")
    return {"status": "ok"}

# Module-level side effect removed (was: print(3/0))