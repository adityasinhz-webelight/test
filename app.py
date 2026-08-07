from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/")
async def read_root():
    try:
        return {"Hello": "World"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.pass()
async func def():
    print("a")

print(3/1)