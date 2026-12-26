# Updatable-Easy-Button
I made this Staples inspired big easy button, but it is entirely 3D printed and you can make it speak and show anything you want!

# Contents

[Pictures](#pictures-of-the-project)<br>
[How it works](#how-it-works)<br>
[Matrix](#matrix)<br>
[Speaker](#speaker)<br>
[Case](#case)<br>
[BOM](#bill-of-materials-electric-components)<br>

## Pictures of the project

<img width="167" height="76" alt="WhatsApp Image 2026-07-16 at 19 56 24 (2)" src="https://github.com/user-attachments/assets/c12250c2-a737-4fe2-8dd2-f8694362e664" />
<img width="167" height="76" alt="WhatsApp Image 2026-07-16 at 19 56 24 (1)" src="https://github.com/user-attachments/assets/ea84ed18-ed79-4549-be2c-5c72f600e9e9" />
<br>
<img width="167" height="76" alt="WhatsApp Image 2026-07-16 at 19 56 23 (3)" src="https://github.com/user-attachments/assets/050a2b43-8bd4-47a6-ac51-df6479f5b6e0" />
<img width="167" height="76" alt="WhatsApp Image 2026-07-16 at 19 56 21" src="https://github.com/user-attachments/assets/d8cdc08c-efc5-4632-b5cf-f0bc010bb24e" />
<br>
<img width="76" height="167" alt="WhatsApp Image 2026-07-16 at 19 56 20 (1)" src="https://github.com/user-attachments/assets/cd391588-5b07-4eff-926f-93d17f334f90" />
<img width="76" height="167" alt="WhatsApp Image 2026-07-16 at 19 56 23" src="https://github.com/user-attachments/assets/3a27b525-3780-483a-9e2c-b46a568d9543" />
<img width="76" height="167" alt="WhatsApp Image 2026-07-16 at 19 56 23 (2)" src="https://github.com/user-attachments/assets/17bce2bb-e4fe-40bb-b398-504d4dbfb448" />
<img width="76" height="167" alt="WhatsApp Image 2026-07-16 at 19 56 22 (1)" src="https://github.com/user-attachments/assets/80627669-e05b-4296-a6c8-90f28469a911" />

## How it works

This project is rather simple and is possible to recreate in a bare way on a breadboard, with all the components doing their designated tasks. When you click the button, that signal is the call that then makes the MAX98357A play the sound on the speaker, while the 8x8 ultra-bright matrix display and backpack scroll text of what the user wants to say. After powering on, there is also a small red LED light that comes on.

The code addresses each letter of the alphabet along with a ?, !, . and - with binary literals like `0b00110`. This allows an inputted text phrase like 'easy' to be made with many of these binary literals, to tell the display what to show as what letter, and put them together in a legible way. It scrolls by moving each displayed 8x8 one pixel to the left each time using the offset tool from the `adafruit_ht16k33.matrix` library.

## Matrix

I use the 1.2" 8 x 8 Ultra Bright Square White LED Matrix + Backpack from Adafruit, and this arrangement is super simple to work with if done correctly. Using this 
[article](https://learn.adafruit.com/adafruit-led-backpack/1-2-8x8-matrix) you can also find code, but it may not be for the ultra bright version, so you can use my code and setup for reference. 

Remember to solder the display the correct way on the backpack if you have not already done so, as it was a pain to redo and flip after I soldered it the wrong way. Adafruit does explicitly mention this so check out their exact assembly guide, and they do also say it is near impossible to desolder if done wrong.

For anyone who might have soldered it the wrong way and found it didn't work, here is how I desoldered it and made do. First, you get a craft knife with a sharp blade, and using the small corner bits on the bottom of the display, you can actually access the pins and snip them from the soldered backpack. Then, I found it easy to bend the shortened pins back straight, but one should be careful not to break them off, as if that happens it is extremely hard to reuse. After you have procured the matrix from the separate backpack, grab some headers to expand the small pins on the backpack. Remove each metal pin from the plastic holder on the header, and then push it into the soldered and cut pin on the backpack, from the bottom onto the top. You can heat the pins and the use tweezers to push them in accurately. You should them have some pins popping out of the top of the backpack to then be soldered back to the display. This step is quite delicate, but what you lastly have to do is align the matrix on the backpack so the pins touch the newly installed headers and are accessible through the soldering iron tip, to apply solder and hold together.

## Speaker

Powered by the previously mentioned MAX98357A amplifier, I use a generic speaker with this amplifier board to output sounds without need for an SD card or complex arrangement. I use the power pins and the LRC, BCLK and DIN pins. This setup and code can easily be found on this [article](https://learn.adafruit.com/adafruit-max98357-i2s-class-d-mono-amp/circuitpython-wiring-test).

Then using the code on this repo, or the example code, you can upload a `mp3` or `wav` file to the microcontroller's drive through your computer, with an appropriate name matching the one used in your code to play that file. Keep in mind you cannot play long files or songs because of the small storage amount on your microcontroller's memory.

## Case

This case was an edited version of [this](https://www.printables.com/model/80920-shut-up-easy-button/files) easy button on Printables, and AMP code helped redesign the base to have the right height and sloped structure. The top/button cap is painted red with acrylic paint, and the matrix is inserted. The Pico, speaker and power LED all sit on the CutOut.stl file's base and are hot glued in place. Then, you can sand down and neatly fit on the other base piece and glue that in place to go around the wall with port cutouts.

I used some janky methods inside the button, like using another key switch to click better and not get stuck; and using Lego pieces and other random things to support the button cap with correct orientation.

## Bill of Materials (Electric components)
| Part | Where to buy |
| :--- | :---: |
| Raspberry Pi Pico | [PiHut](https://thepihut.com/products/raspberry-pi-pico-w) |
| Small 1.2" 8 x 8 Ultra Bright Square White LED Matrix + Backpack | [PiHut](https://thepihut.com/products/adafruit-small-1-2-8x8-ultra-bright-square-white-led-matrix-backpack) |
| MAX98357A | [PiHut](https://thepihut.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) |
| Speaker | [PiHut](https://thepihut.com/products/mini-oval-speaker-8-ohm-1-watt) |
| LED | Anywhere |
| Key Switches | Anywhere, no specific type NEEDED |

All these products are also sold through other vendors such as AliExpress or Amazon for much cheaper if you want to find them there. 
