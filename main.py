from random import choice
from machine import Pin
from time import sleep_ms

MARK = 22
DEALER_STOP = 18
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
    Pin(18, Pin.OUT, value=0),
]
"""

led[0].value(1)

print("Velkominn í leikinn okkar")
money=1500

while money >= 100:
    print(f"Þú átt {money} krónur")

    vedmal =100
    while True:
        takki = -1
        while takki == -1:
            for i in range(3):
                if takkar[i].value() ==0:
                    sleep_ms(20)
                    if takkar[i].value() ==0:
                        sleep_ms(10)
                    takki =i
                    break
            sleep_ms(10)
        if takki == 0 and vedmal +100 <= money:
            vedmal += 100
        elif takki == 1 and vedmal > 100:
            vedmal -= 100
        elif takki ==2:
            print(f"Þú veðjaðir {vedmal}")
            break
        print(f"Veðmál: {vedmal}")
        
