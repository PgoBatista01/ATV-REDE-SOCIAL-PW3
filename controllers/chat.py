from flask import request
from flask_socketio import emit, join_room, leave_room


CHANNELS = {"geral": "Canal Earthrealm", "lore": "Arquivo de Lore", "ships": "Relacionamentos e ships", "desafios": "Mini desafios"}


def init_app(socketio):
    @socketio.on("connect")
    def handle_connect():
        print(f"Conexão Socket.IO iniciada: {request.sid}")

    @socketio.on("join")
    def handle_join(data):
        channel = str(data.get("channel", "geral"))[:30]
        if channel not in CHANNELS:
            channel = "geral"
        nickname = str(data.get("nickname", "Kombatente"))[:100]
        join_room(channel)
        emit("join", {"nickname": nickname, "channel": channel, "label": CHANNELS[channel]}, to=channel)

    @socketio.on("switch_channel")
    def handle_switch_channel(data):
        old_channel = str(data.get("old_channel", "geral"))[:30]
        new_channel = str(data.get("channel", "geral"))[:30]
        if new_channel not in CHANNELS:
            new_channel = "geral"
        leave_room(old_channel)
        join_room(new_channel)
        emit("channel_changed", {"channel": new_channel, "label": CHANNELS[new_channel]})

    @socketio.on("msg")
    def handle_msg(data):
        channel = str(data.get("channel", "geral"))[:30]
        if channel not in CHANNELS:
            channel = "geral"
        nickname = str(data.get("nickname", "Kombatente"))[:100]
        msg = str(data.get("msg", "")).strip()[:500]
        if msg:
            emit("showmsg", {"nickname": nickname, "msg": msg, "channel": channel}, to=channel)
