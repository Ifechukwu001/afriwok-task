from fastapi import FastAPI


application = FastAPI()


@application.get("/ip/health")
async def health(): ...


@application.get("/ip/{ip}")
async def read_ip(ip: str):
    return {"ip": ip}
