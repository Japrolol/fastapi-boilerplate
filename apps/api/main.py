from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.app.controllers.auth.auth_controller import auth_router
from src.app.core.container import Container
from src.app.core.queue import close_arq_pool
from src.app.realtime.socket_server import create_socket_server


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    try:
        yield
    finally:
        await close_arq_pool()
        engine = app.container.engine()
        await engine.dispose()


def create_app() -> FastAPI:
    container = Container()
    container.wire(
        modules=[
            "src.app.controllers.auth.auth_controller",
            "src.app.core.dependencies",
        ]
    )
    settings = container.config()

    app = FastAPI(title=settings.app_name, version="0.1.0", lifespan=lifespan)
    app.container = container

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_allow_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(auth_router)
    socket_server, socket_app = create_socket_server()
    app.state.socket_server = socket_server
    app.mount("/api/ws", socket_app)

    @app.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
