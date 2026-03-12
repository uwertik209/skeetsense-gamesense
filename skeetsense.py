import pymem
import pymem.process
import json
import threading
import time
import keyboard

class SkeetCore:
    def __init__(self):
        self.pm = None
        self.client = None
        self.offsets = {}
        self.toggle = {"bhop": False, "radar": False, "wh": False}
        self.load_config()

    def load_config(self):
        with open("config.json", "r") as f:
            data = json.load(f)
            self.offsets = {k: int(v, 16) for k, v in data["offsets"].items()}
            self.settings = data["settings"]

    def connect(self):
        try:
            self.pm = pymem.Pymem("csgo.exe")
            self.client = pymem.process.module_from_name(self.pm.process_handle, "client.dll").lpBaseOfDll
            return True
        except: return False

    # --- ФУНКЦИИ ЧИТА ---
    def do_bhop(self):
        while self.toggle["bhop"]:
            if keyboard.is_pressed("space"):
                player = self.pm.read_int(self.client + self.offsets["dwLocalPlayer"])
                if player:
                    on_ground = self.pm.read_int(player + self.offsets["m_fFlags"])
                    if on_ground in [257, 263]: # Стоит на земле
                        self.pm.write_int(self.client + self.offsets["dwForceJump"], 6)
            time.sleep(0.01)

    def do_radar(self):
        while self.toggle["radar"]:
            ent_list = self.client + self.offsets["dwEntityList"]
            for i in range(1, 32):
                entity = self.pm.read_int(ent_list + i * 0x10)
                if entity:
                    self.pm.write_bool(entity + self.offsets["m_bSpotted"], True)
            time.sleep(0.1)

    def do_wh(self):
        while self.toggle["wh"]:
            glow_manager = self.pm.read_int(self.client + self.offsets["dwGlowObjectManager"])
            for i in range(1, 32):
                entity = self.pm.read_int(self.client + self.offsets["dwEntityList"] + i * 0x10)
                if entity:
                    team = self.pm.read_int(entity + self.offsets["m_iTeamNum"])
                    glow_index = self.pm.read_int(entity + 0x10408) # GlowIndex обычно статичен
                    
                    # Цвет: Террористы (2) - Красный, Спецназ (3) - Синий
                    r, g, b = (1.0, 0.0, 0.0) if team == 2 else (0.0, 0.0, 1.0)
                    
                    base = glow_manager + glow_index * 0x38
                    self.pm.write_float(base + 0x8, r)      # Red
                    self.pm.write_float(base + 0xC, g)      # Green
                    self.pm.write_float(base + 0x10, b)     # Blue
                    self.pm.write_float(base + 0x14, 0.8)   # Alpha
                    self.pm.write_bool(base + 0x28, True)   # RenderWhenOccluded
            time.sleep(0.02)

    def switch(self, feature):
        self.toggle[feature] = not self.toggle[feature]
        if self.toggle[feature]:
            threading.Thread(target=getattr(self, f"do_{feature}"), daemon=True).start()
