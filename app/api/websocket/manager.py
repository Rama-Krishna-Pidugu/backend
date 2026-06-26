import socketio
import logging

logger = logging.getLogger(__name__)

class ConnectionManager:
    def __init__(self):
        # Using asynchronous socketio server
        self.sio = socketio.AsyncServer(async_mode='asgi', cors_allowed_origins='*')
        self.app = socketio.ASGIApp(self.sio)
        self.register_events()

    def register_events(self):
        @self.sio.event
        async def connect(sid, environ):
            logger.info(f"Client connected: {sid}")

        @self.sio.event
        async def disconnect(sid):
            logger.info(f"Client disconnected: {sid}")

    async def broadcast(self, event: str, data: dict):
        await self.sio.emit(event, data)

    async def emit_to_client(self, sid: str, event: str, data: dict):
        await self.sio.emit(event, data, to=sid)

ws_manager = ConnectionManager()
