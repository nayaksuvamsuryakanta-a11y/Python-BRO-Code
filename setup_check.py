"""Check the course environment and its sample assets."""
import os

os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")

import pygame
import requests
from PyQt5.QtCore import QTimer
from PyQt5.QtWidgets import QApplication, QLabel
import PyQt5

print(f"PyQt5: {PyQt5.QtCore.PYQT_VERSION_STR}")
print(f"requests: {requests.__version__}")
print(f"pygame: {pygame.version.ver}")

pygame.mixer.init()
print("pygame.mixer.init(): OK")

response = requests.get("https://pokeapi.co/api/v2/pokemon/pikachu", timeout=10)
print(f"PokéAPI HTTP status: {response.status_code}")
response.raise_for_status()

app = QApplication.instance() or QApplication([])
window = QLabel("PyQt5 setup check passed")
window.show()
QTimer.singleShot(1000, app.quit)
app.exec_()
print("PyQt5 window: opened and closed")
