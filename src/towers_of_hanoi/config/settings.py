import os

N_DISKS: int = int(os.environ.get("N_DISKS", 4))
FPS: int = int(os.environ.get("FPS", 20))
OUTPUT_PATH: str = os.environ.get("OUTPUT_PATH", "output/hanoi.gif")
