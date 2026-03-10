from fastapi import FastAPI

app = FastAPI(title="Compliance Photo Gallery")

@app.get("/")
async def root():
    return {"message": "Welcome to the Compliance Photo Gallery API"}
