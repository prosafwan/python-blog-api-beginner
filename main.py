import uvicorn
# import asyncio
# from app.core.db import init_db

if __name__ == "__main__":
    uvicorn.run("app.app:app", host="0.0.0.0", port=8000, reload=True)
    # asyncio.run(init_db())
