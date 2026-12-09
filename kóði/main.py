from random import choice
from machine import Pin, SoftI2C, Timer
from time import sleep_ms
from I2C_LCD import I2cLcd
from buzzer_music import music

i2c = SoftI2C(scl=Pin(13), sda=Pin(14), freq=400000)
taeki = i2c.scan()
if taeki == []:
    i2c = SoftI2C(scl=Pin(14), sda=Pin(13), freq=400000)
    taeki = i2c.scan()

lcd = I2cLcd(i2c, taeki[0], 2, 16)

þ = [0B10000,
     0B10000,
     0B11100,
     0B10010,
     0B10010,
     0B11100,
     0B10000,
     0B10000]
ú = [0B00010,
     0B00100,
     0B10001,
     0B10001,
     0B10001,
     0B10011,
     0B01101,
     0B00000]
lcd.custom_char(0, þ)
lcd.custom_char(1, ú)
thu = chr(0) + chr(1)

MARK = 22
DEALER_STOP = 17
spil = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]

raudur = Pin(10, Pin.IN, Pin.PULL_UP)
graenn = Pin(11, Pin.IN, Pin.PULL_UP)
gulur = Pin(12, Pin.IN, Pin.PULL_UP)

led_raudur = Pin(15, Pin.OUT, value=1)
led_graenn = Pin(16, Pin.OUT, value=1)
led_gulur = Pin(17, Pin.OUT, value=1)

song = (
    "0 E5 3 0;0 C4 1 0;4 E5 3 0;8 E5 7 0;8 G3 1 0;"
    "16 E5 3 0;16 C4 1 0;20 E5 3 0;24 E5 7 0;24 G3 1 0;"
    "32 E5 3 0;32 C4 1 0;36 G5 3 0;40 C5 5 0;40 G3 1 0;46 D5 2 0;"
    "48 E5 14 0;48 C4 1 0;56 G3 1 0;"
    "64 F5 3 0;64 F3 1 0;68 F5 3 0;72 F5 5 0;72 C4 1 0;78 F5 2 0;"
    "80 F5 3 0;80 C4 1 0;84 E5 3 0;88 E5 3 0;88 G3 1 0;92 E5 1 0;94 E5 1 0;"
    "96 E5 3 0;96 D4 1 0;100 D5 3 0;104 D5 3 0;104 A3 1 0;108 E5 3 0;"
    "112 D5 7 0;112 G3 1 0;120 G5 7 0;120 D4 1 0;"
    "128 E5 3 0;128 C4 1 0;132 E5 3 0;136 E5 7 0;136 G3 1 0;"
    "144 E5 3 0;144 C4 1 0;148 E5 3 0;152 E5 7 0;152 G3 1 0;"
    "160 E5 3 0;160 C4 1 0;164 G5 3 0;168 C5 5 0;168 G3 1 0;174 D5 2 0;"
    "176 E5 14 0;176 C4 1 0;184 G3 1 0;"
    "192 F5 3 0;192 F3 1 0;196 F5 3 0;200 F5 5 0;200 C4 1 0;206 F5 2 0;"
    "208 F5 3 0;208 C4 1 0;212 E5 3 0;216 E5 3 0;216 G3 1 0;220 E5 1 0;222 E5 1 0;"
    "224 G5 3 0;224 G3 1 0;228 G5 3 0;232 F5 3 0;232 D4 1 0;236 D5 3 0;"
    "240 C5 14 0;240 C4 1 0;248 G3 1 0"
)

lag = music(song, pins=[Pin(7)], tempo=3, looping=True)
klukka = Timer(0)
klukka.init(period=40, mode=Timer.PERIODIC, callback=lambda t: lag.tick())

while True:
    peningur = 1500
    bet = 100

    while peningur > 0:
        if bet > peningur:
            bet = peningur

        while True:
            lcd.clear()
            lcd.move_to(0, 0)
            lcd.putstr(str(peningur) + "kr Bet:" + str(bet))
            lcd.move_to(0, 1)
            lcd.putstr("-100 +100 Byrja")

            while raudur.value() == 1 and graenn.value() == 1 and gulur.value() == 1:
                sleep_ms(10)

            if raudur.value() == 0:
                if bet > 100:
                    bet = bet - 100
            elif graenn.value() == 0:
                if bet < peningur:
                    bet = bet + 100
            else:
                break
            sleep_ms(300)

        sleep_ms(300)

        vedmal = bet
        spilari = choice(spil) + choice(spil)
        fjoldi = 2
        gjafari = choice(spil)
        falid = choice(spil)

        while spilari < MARK:
            lcd.clear()
            lcd.move_to(0, 0)
            lcd.putstr("Gjafari: " + str(gjafari) + " + ?")
            lcd.move_to(0, 1)
            lcd.putstr(thu + ": " + str(spilari) + " Bet:" + str(vedmal))

            while raudur.value() == 1 and graenn.value() == 1 and gulur.value() == 1:
                sleep_ms(10)

            if raudur.value() == 0:
                break
            elif graenn.value() == 0:
                spilari = spilari + choice(spil)
                fjoldi = fjoldi + 1
            elif fjoldi == 2 and peningur >= vedmal * 2:
                vedmal = vedmal * 2
                spilari = spilari + choice(spil)
                break
            sleep_ms(300)

        gjafari = gjafari + falid

        if spilari <= MARK:
            while gjafari < DEALER_STOP:
                gjafari = gjafari + choice(spil)

        if spilari > MARK:
            texti = "Sprakk!"
            peningur = peningur - vedmal
        elif gjafari > MARK or spilari > gjafari:
            texti = "Sigur!"
            peningur = peningur + vedmal
        elif spilari == gjafari:
            texti = "Jafnt!"
        else:
            texti = "Tap!"
            peningur = peningur - vedmal

        lcd.clear()
        lcd.move_to(0, 0)
        lcd.putstr("Gjafari:" + str(gjafari) + " " + thu + ":" + str(spilari))
        lcd.move_to(0, 1)
        lcd.putstr(texti + " " + str(peningur) + "kr")
        sleep_ms(3000)