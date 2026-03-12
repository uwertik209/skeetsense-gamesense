import os
from skeetsense import SkeetCore

class MegaConsole:
    def __init__(self):
        self.cheat = SkeetCore()
        os.system("cls")
        print(">> Поиск CS:GO...")
        while not self.cheat.connect(): pass
        print(">> Подключено к CS:GO!")

    def ui(self):
        os.system("cls")
        t = self.cheat.toggle
        print("="*30 + "\n  MEGASENSE.CC - EXTERNAL\n" + "="*30)
        print(f" [1] BHOP:   [{'ON' if t['bhop'] else 'OFF'}]")
        print(f" [2] RADAR:  [{'ON' if t['radar'] else 'OFF'}]")
        print(f" [3] GLOW WH:[{'ON' if t['wh'] else 'OFF'}]")
        print(f" [4] RELOAD CONFIG")
        print( " [0] EXIT")
        print("="*30)

    def run(self):
        while True:
            self.ui()
            cmd = input("Select: ")
            if cmd == "1": self.cheat.switch("bhop")
            elif cmd == "2": self.cheat.switch("radar")
            elif cmd == "3": self.cheat.switch("wh")
            elif cmd == "4": self.cheat.load_config()
            elif cmd == "0": break

if __name__ == "__main__":
    MegaConsole().run()
