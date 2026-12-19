from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"status": "ok"}

@app.get("/echo/{text}")
async def echo(text: str):
    return {"echo": "How is Ishaan?"}


@app.get("/health")
async def health():
    return {"status": "ok"}