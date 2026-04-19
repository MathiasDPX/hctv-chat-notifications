from desktop_notifier import DesktopNotifier, Icon
from websockets.sync.client import connect
from websockets import ClientConnection
from dotenv import load_dotenv
from pathlib import Path
from time import sleep
import threading
import asyncio
import json
import os

load_dotenv()

STREAM_NAME = os.environ['STREAM_NAME']
GRANT = os.environ['GRANT']
IGNORE_BOT = os.getenv('IGNORE_BOT', 'false') == 'true'
IGNORE_OWNER = os.getenv('IGNORE_OWNER', 'false') == 'true'

notifier = DesktopNotifier(
    app_name="hackclub.tv",
    app_icon=Icon(path=Path("./logo.webp").absolute())
)

notification_loop = asyncio.new_event_loop()


def run_notification_loop():
    asyncio.set_event_loop(notification_loop)
    notification_loop.run_forever()

print(f"Connecting to {STREAM_NAME}'s chat...")
print(f"Ignore bots: {IGNORE_BOT}")
print(f"Ignore owner: {IGNORE_OWNER}")
print("---")

ws_url = f"wss://hackclub.tv/api/stream/chat/ws/{STREAM_NAME}?grant={GRANT}"

notification_thread = threading.Thread(target=run_notification_loop, daemon=True)
notification_thread.start()

def pingpong(ws:ClientConnection):
    while True:
        ws.send(json.dumps({"type": "ping"}))
        sleep(5)

async def send_notification(author, message):
    await notifier.send(
        title="Chat message",
        message=f"{author}: {message}"
    )

with connect(ws_url) as ws:
    pp_thread = threading.Thread(target=pingpong, args=(ws,))
    pp_thread.start()
    
    while True:
        raw = ws.recv()
        message = json.loads(raw)
        typ = message['type']
        
        if typ != "message":            
            continue
        
        user = message['user']
            
        if user.get('isBot', False) and IGNORE_BOT:
            continue
        if user.get('channelRole') == 'owner' and IGNORE_OWNER:
            continue
            
        username = user['username']
        content = message['message']
        
        print(f"{username} said '{content}'")
        asyncio.run_coroutine_threadsafe(
            send_notification(username, content),
            notification_loop,
        )
