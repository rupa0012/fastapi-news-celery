import time
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from .logger import logger

class ProcessTimeMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):

        if request.url.path in ["/openapi.json", "/docs", "/redoc"]:
            return await call_next(request)
        
        start_time = time.time()
        logger.info(f"Request started at: {start_time}")
        
        response = await call_next(request)
        end_time = time.time()
        logger.info(f"Request started at: {end_time}")

        total_time = (end_time- start_time) *1000
        if response.headers.get("content-type") == "application/json":
            body = b""
            async for chunk in response.body_iterator:
                body += chunk

            import json
            data = json.loads(body)

            data = {
                "data": data,
                "total_time_taken": round(total_time, 2)
            }

            from fastapi.responses import JSONResponse
            return JSONResponse(content=data)

        return response