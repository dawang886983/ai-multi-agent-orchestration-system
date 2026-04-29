from fastapi import FastAPI
from core.orchestrator import Orchestrator

app = FastAPI()

@app.get("/run")
async def run():
    o = Orchestrator()
    return await o.run_pipeline()
