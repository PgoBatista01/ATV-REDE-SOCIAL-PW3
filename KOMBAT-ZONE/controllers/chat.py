from flask import request
from flask_socketio import emit


def init_app(socketio):
    @socketio.on("connect")
    def handle_connect(): print(f"Conexão Socket.IO iniciada: {request.sid}")

    @socketio.on("join")
    def handle_join(data):
        nickname = str(data.get("nickname", "Kombatente"))[:100]
        emit("join", {"nickname": nickname}, broadcast=True)

    @socketio.on("msg")
    def handle_msg(data):
        nickname = str(data.get("nickname", "Kombatente"))[:100]; msg = str(data.get("msg", "")).strip()[:500]
        if msg: emit("showmsg", {"nickname": nickname, "msg": msg}, broadcast=True)
