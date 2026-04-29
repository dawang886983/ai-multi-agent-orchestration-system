import asyncio
from core.orchestrator import Orchestrator

async def main():
    orchestrator = Orchestrator()
    result = await orchestrator.run_pipeline()
    print("FINAL RESULT:", result)

if __name__ == "__main__":
    asyncio.run(main())
