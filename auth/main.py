from typing import Annotated
from fastapi import FastAPI, Header, HTTPException


application = FastAPI()


authenticated: dict[str, bool] = {}


@application.get("/auth/health")
async def health(): ...


@application.get("/auth/login")
async def login(x_forwarded_for: Annotated[str, Header(alias="X-Forwarded-For")]):
    authenticated[x_forwarded_for] = True
    return {"message": f"User with IP {x_forwarded_for} authenticated"}


@application.get("/auth/authenticate")
async def authenticate(
    x_forwarded_for: Annotated[str, Header(alias="X-Forwarded-For")],
):
    if x_forwarded_for not in authenticated:
        raise HTTPException(400, "Unauthenticated user")
    return {"message": "Authenticated"}


@application.get("/auth/logout")
async def logout(x_forwarded_for: Annotated[str, Header(alias="X-Forwarded-For")]):
    authenticated.pop(x_forwarded_for, None)
    return {"message": f"User with IP {x_forwarded_for} logged out"}
