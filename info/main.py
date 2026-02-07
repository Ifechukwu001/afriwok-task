from fastapi import FastAPI


application = FastAPI()


@application.get("/info/health")
async def health(): ...


@application.get("/info/{info}")
async def read_info(info: str):
    return {"info": info}
