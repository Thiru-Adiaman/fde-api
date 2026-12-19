from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"status": "ok"}

@app.get("/echo/{text}")
async def echo(text: str):
    if text == "firstMessage":
        return "How is Ishaan?"
    else:
        return "Hi, this is my first publicly deployed web service!"



@app.get("/health")
async def health():
    return {"status": "ok"}