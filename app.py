from fastapi import FastAPI

app = FastAPI(model="gpt-4o-mini")  # Specify the model you want to use

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.pass()
async func def():
    print("a")

# Module-level side effect removed (was: print(3/0))