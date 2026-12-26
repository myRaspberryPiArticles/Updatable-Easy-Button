import board
import busio
import time
import digitalio
from adafruit_ht16k33.matrix import Matrix8x8
import audiobusio
import audiomp3

audio = audiobusio.I2SOut(board.GP0, board.GP1, board.GP2)
decoder = audiomp3.MP3Decoder(open("sound.mp3", "rb"))

btn = digitalio.DigitalInOut(board.GP15)
btn.pull = digitalio.Pull.UP
i2c = busio.I2C(board.GP13, board.GP12)
matrix = Matrix8x8(i2c)

matrix.brightness = 0.3
led = digitalio.DigitalInOut(board.GP6)
led.direction = digitalio.Direction.OUTPUT

led.value = True

def outline():
    matrix[0, 1] = 1
    matrix[0, 2] = 1
    matrix[0, 3] = 1
    matrix[0, 4] = 1
    matrix[0, 5] = 1
    matrix[0, 6] = 1
    matrix[0, 7] = 1
    matrix[0, 8] = 1
    matrix[1, 0] = 1
    matrix[2, 0] = 1
    matrix[3, 0] = 1
    matrix[4, 0] = 1
    matrix[5, 0] = 1
    matrix[6, 0] = 1
    matrix[7, 0] = 1
    matrix[8, 0] = 1
    matrix[0, 0] = 1
    matrix[8, 7] = 1
    matrix[7, 7] = 1
    matrix[6, 7] = 1
    matrix[5, 7] = 1
    matrix[4, 7] = 1
    matrix[3, 7] = 1
    matrix[2, 7] = 1
    matrix[1, 7] = 1
    matrix[0, 7] = 1
    matrix[7, 8] = 1
    matrix[7, 7] = 1
    matrix[7, 6] = 1
    matrix[7, 5] = 1
    matrix[7, 4] = 1
    matrix[7, 3] = 1
    matrix[7, 2] = 1
    matrix[7, 1] = 1
    matrix[7, 0] = 1
    

while True:
    if not btn.value:
       print("pressed")
       audio.play(decoder)
       matrix.fill(1)
       time.sleep(0.2)
       matrix.fill(0)
       outline() 
       time.sleep(0.4)
       
    else:
        outline()
