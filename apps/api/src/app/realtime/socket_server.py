import socketio


def create_socket_server() -> tuple[socketio.AsyncServer, socketio.ASGIApp]:
    sio = socketio.AsyncServer(
        async_mode="asgi",
        cors_allowed_origins="*",
        transports=["websocket", "polling"],
    )

    @sio.event
    async def connect(sid: str, environ: dict, auth: dict | None) -> None:
        _ = environ
        await sio.emit(
            "server:connected",
            {"sid": sid, "authenticated": bool(auth)},
            to=sid,
        )

    @sio.event
    async def disconnect(sid: str) -> None:
        _ = sid
        return None

    @sio.event
    async def ping(sid: str, data: dict | None = None) -> None:
        await sio.emit("pong", {"ok": True, "echo": data or {}}, to=sid)

    socket_app = socketio.ASGIApp(socketio_server=sio, socketio_path=None)
    return sio, socket_app
