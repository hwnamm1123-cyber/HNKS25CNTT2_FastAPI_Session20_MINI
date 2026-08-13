from database import create_all_broad
from models import *
from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from routers import StuRouter
from respond import StandardResponse
from typing import cast, Any

create_all_broad()

app = FastAPI()

app.include_router(StuRouter)

@app.get("/")
def home():
    return {
        "message" : "API đanng chạy !"
    }
    
@app.exception_handler(HTTPException)
def http_handler_exception(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content= StandardResponse(
            statusCode= exc.status_code,
            message=exc.detail,
            error= "ERR-STUDENT-01" if exc.status_code == 404 else "ERR-CLASS-01",
            path=request.url.path,
            data= None
        ).model_dump(mode = "json")
    )

@app.exception_handler(RequestValidationError)
def validate_exception_handler(request: Request, exc: RequestValidationError):
    error = cast(list[dict[str, Any]], exc.errors())
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content= StandardResponse(
            statusCode= status.HTTP_422_UNPROCESSABLE_CONTENT,
            message="UNPROCESSABLE_CONTENT",
            error= error,
            path=request.url.path,
            data= None
        ).model_dump(mode = "json")
    )