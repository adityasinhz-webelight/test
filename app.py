from fastapi import FastAPI

app = FastAPI(title="Test API", version="1.0.0")

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.pass()
async func def():
    print("a")

# Module-level side effect removed (was: print(3/0))