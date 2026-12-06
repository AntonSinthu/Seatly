from fastapi import FastAPI

app = FastAPI(title="Seatly Booking")

@app.get("/")
async def root():
    return{"data" : "on root"}

@app.get("/health")
async def health():
    return {"health" : "ok"}