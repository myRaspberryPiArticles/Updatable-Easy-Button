import audiobusio
import audiomp3
import board

audio = audiobusio.I2SOut(board.GP0, board.GP1, board.GP2)
decoder = audiomp3.MP3Decoder(open("sound.mp3", "rb"))

audio.play(decoder)
