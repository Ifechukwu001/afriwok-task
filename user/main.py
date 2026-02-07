from fastapi import FastAPI


application = FastAPI()


@application.get("/user/health")
async def health(): ...


@application.get("/user/{user}")
async def read_user(user: str):
    return {"user": user, "role": "admin"}
