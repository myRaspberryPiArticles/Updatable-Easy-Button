import board
import busio
import time
import digitalio
from adafruit_ht16k33.matrix import Matrix8x8
import audiobusio
import audiomp3

audio = audiobusio.I2SOut(board.GP0, board.GP1, board.GP2)
mp3_file = open("sound.mp3", "rb")
decoder = audiomp3.MP3Decoder(mp3_file)

btn = digitalio.DigitalInOut(board.GP15)
btn.pull = digitalio.Pull.UP

i2c = busio.I2C(board.GP13, board.GP12, frequency=400_000)  # Faster I2C reduces frame push time
matrix = Matrix8x8(i2c, auto_write=False)
matrix.brightness = 0.3

led = digitalio.DigitalInOut(board.GP6)
led.direction = digitalio.Direction.OUTPUT
led.value = True

FLIP_X = True   # Mirror left-to-right (most common "flipped backwards" fix)
FLIP_Y = True   # Mirror top-to-bottom (set True for upside-down)
ROTATE_90 = False  # Set True if text scrolls vertically

FONT_5X7 = {
    " ": [0b00000, 0b00000, 0b00000, 0b00000, 0b00000, 0b00000, 0b00000],
    "A": [0b01110, 0b10001, 0b10001, 0b11111, 0b10001, 0b10001, 0b10001],
    "B": [0b11110, 0b10001, 0b10001, 0b11110, 0b10001, 0b10001, 0b11110],
    "C": [0b01110, 0b10001, 0b10000, 0b10000, 0b10000, 0b10001, 0b01110],
    "D": [0b11100, 0b10010, 0b10001, 0b10001, 0b10001, 0b10010, 0b11100],
    "E": [0b11111, 0b10000, 0b10000, 0b11110, 0b10000, 0b10000, 0b11111],
    "F": [0b11111, 0b10000, 0b10000, 0b11110, 0b10000, 0b10000, 0b10000],
    "G": [0b01110, 0b10001, 0b10000, 0b10111, 0b10001, 0b10001, 0b01111],
    "H": [0b10001, 0b10001, 0b10001, 0b11111, 0b10001, 0b10001, 0b10001],
    "I": [0b01110, 0b00100, 0b00100, 0b00100, 0b00100, 0b00100, 0b01110],
    "J": [0b00111, 0b00010, 0b00010, 0b00010, 0b10010, 0b10010, 0b01100],
    "K": [0b10001, 0b10010, 0b10100, 0b11000, 0b10100, 0b10010, 0b10001],
    "L": [0b10000, 0b10000, 0b10000, 0b10000, 0b10000, 0b10000, 0b11111],
    "M": [0b10001, 0b11011, 0b10101, 0b10101, 0b10001, 0b10001, 0b10001],
    "N": [0b10001, 0b11001, 0b10101, 0b10011, 0b10001, 0b10001, 0b10001],
    "O": [0b01110, 0b10001, 0b10001, 0b10001, 0b10001, 0b10001, 0b01110],
    "P": [0b11110, 0b10001, 0b10001, 0b11110, 0b10000, 0b10000, 0b10000],
    "Q": [0b01110, 0b10001, 0b10001, 0b10001, 0b10101, 0b10010, 0b01101],
    "R": [0b11110, 0b10001, 0b10001, 0b11110, 0b10100, 0b10010, 0b10001],
    "S": [0b01111, 0b10000, 0b10000, 0b01110, 0b00001, 0b00001, 0b11110],
    "T": [0b11111, 0b00100, 0b00100, 0b00100, 0b00100, 0b00100, 0b00100],
    "U": [0b10001, 0b10001, 0b10001, 0b10001, 0b10001, 0b10001, 0b01110],
    "V": [0b10001, 0b10001, 0b10001, 0b10001, 0b10001, 0b01010, 0b00100],
    "W": [0b10001, 0b10001, 0b10001, 0b10101, 0b10101, 0b11011, 0b10001],
    "X": [0b10001, 0b10001, 0b01010, 0b00100, 0b01010, 0b10001, 0b10001],
    "Y": [0b10001, 0b10001, 0b01010, 0b00100, 0b00100, 0b00100, 0b00100],
    "Z": [0b11111, 0b00001, 0b00010, 0b00100, 0b01000, 0b10000, 0b11111],
    "0": [0b01110, 0b10011, 0b10101, 0b10101, 0b11001, 0b10001, 0b01110],
    "1": [0b00100, 0b01100, 0b00100, 0b00100, 0b00100, 0b00100, 0b01110],
    "2": [0b01110, 0b10001, 0b00001, 0b00110, 0b01000, 0b10000, 0b11111],
    "3": [0b11110, 0b00001, 0b00001, 0b01110, 0b00001, 0b00001, 0b11110],
    "4": [0b00010, 0b00110, 0b01010, 0b10010, 0b11111, 0b00010, 0b00010],
    "5": [0b11111, 0b10000, 0b11110, 0b00001, 0b00001, 0b10001, 0b01110],
    "6": [0b01110, 0b10000, 0b11110, 0b10001, 0b10001, 0b10001, 0b01110],
    "7": [0b11111, 0b00001, 0b00010, 0b00100, 0b01000, 0b01000, 0b01000],
    "8": [0b01110, 0b10001, 0b10001, 0b01110, 0b10001, 0b10001, 0b01110],
    "9": [0b01110, 0b10001, 0b10001, 0b01111, 0b00001, 0b00001, 0b01110],
    "!": [0b00100, 0b00100, 0b00100, 0b00100, 0b00100, 0b00000, 0b00100],
    "?": [0b01110, 0b10001, 0b00010, 0b00100, 0b00100, 0b00000, 0b00100],
    ".": [0b00000, 0b00000, 0b00000, 0b00000, 0b00000, 0b00000, 0b00100],
    "-": [0b00000, 0b00000, 0b00000, 0b11111, 0b00000, 0b00000, 0b00000],
}

_last_frame = None


def build_text_bitmap(text, spacing=1):
    text = text.upper()
    rows = [[] for _ in range(7)]
    for ch in text:
        glyph = FONT_5X7.get(ch, FONT_5X7[" "])
        for r in range(7):
            row_bits = glyph[r]
            for bit in range(4, -1, -1):
                rows[r].append(1 if (row_bits >> bit) & 1 else 0)
            for _ in range(spacing):
                rows[r].append(0)
    return rows


def render_frame(bitmap, offset, width=8, height=8, y_offset=1):
    frame = [[0] * width for _ in range(height)]
    bitmap_width = len(bitmap[0]) if bitmap else 0
    for r in range(7):
        dest_r = r + y_offset
        if 0 <= dest_r < height:
            for c in range(width):
                src_c = offset + c
                if 0 <= src_c < bitmap_width:
                    frame[dest_r][c] = bitmap[r][src_c]
    return frame


def show_matrix(frame):
    global _last_frame
    key = (FLIP_X, FLIP_Y, ROTATE_90, tuple(tuple(row) for row in frame))
    if key == _last_frame:
        return  # Skip redundant I2C transfer
    _last_frame = key

    matrix.fill(0)
    for r in range(8):
        for c in range(8):
            if frame[r][c]:
                x = 7 - c if FLIP_X else c
                y = 7 - r if FLIP_Y else r
                if ROTATE_90:
                    x, y = 7 - y, x
                matrix[x, y] = 1
    matrix.show()


def scroll_text(text, delay=0.09, loop=False):
    bitmap = build_text_bitmap(text)
    total_cols = len(bitmap[0]) if bitmap else 0

    while True:
        for offset in range(-8, total_cols + 1):
            frame = render_frame(bitmap, offset)
            show_matrix(frame)
            time.sleep(delay)
        if not loop:
            break


while True:
    if not btn.value:
        print("pressed")
        audio.play(decoder)
        scroll_text("Speaker test", delay=0.04, loop=False)
        time.sleep(0.2)
    else:
        time.sleep(0.05)
