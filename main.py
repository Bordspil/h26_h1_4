from random import choice
from machine import SoftI2C, Pin
from time import sleep_ms

MARK = 22
DEALER_STOP = 17
spil = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

"""
takkar = [
    Pin(10, Pin.IN, Pin.PULL_UP),
    Pin(11, Pin.IN, Pin.PULL_UP),
    Pin(12, Pin.IN, Pin.PULL_UP),
]

led = [
    Pin(15, Pin.OUT, value=0),
    Pin(16, Pin.OUT, value=0),
    Pin(17, Pin.OUT, value=0),
]
"""
#wlcd.putstr(text) til að bæta texta við
while True:
    peningur =1500
    wlcd.putstr(peningur)
    