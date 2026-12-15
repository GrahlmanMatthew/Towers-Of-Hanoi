APP_NAME = "towers_of_hanoi"
VERSION = "1.0.0"

PEG_NAMES = ("A", "B", "C")
MAX_DISKS = 10
MIN_DISKS = 1

CANVAS_W = 700
CANVAS_H = 440

# x-centre of each peg in canvas pixels
PEG_XS = (175, 350, 525)

PEG_W = 10
DISK_H = 22
DISK_W_LARGEST = 220
DISK_W_STEP = 18

# y-coordinate of the top surface of the base bar
BASE_Y = 332

# y-coordinate at which the base bar ends (bottom of base)
BASE_BAR_H = 10

# y-coordinate of the bottom of the info panel
PANEL_Y = 352

# y-coordinate (top of disk) for the "flying lane" during animation
FLYING_Y = 30

# peg top (y of top of peg rectangle)
PEG_TOP_Y = BASE_Y - 280
