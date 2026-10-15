from pypresence import Presence
import time

CLIENT_ID = "1541786430756618340"  

rpc = Presence(CLIENT_ID)
rpc.connect()

rpc.update(
    state="Story Mode",
    details="Grand Theft Auto VI",
    large_image="gta6",
    large_text="Grand Theft Auto VI",
    start=time.time(),
    buttons=[
        {"label": "🎮 Join Game", "url": "https://youtu.be/dQw4w9WgXcQ"}
    ]
)

print("Запущено с кнопкой Join Game. Не закрывай окно.")

while True:
    time.sleep(15)