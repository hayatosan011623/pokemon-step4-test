from fastapi import FastAPI

app = FastAPI(title="PokéRed Modernization API")


@app.get("/health")
def health_check():
    return {"status": "ok"}
