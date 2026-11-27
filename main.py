#Tuttugu og tveir
from random import randint, choice
#from machine import Pin ,PMW
magn = 22
spil =[2,3,4,5,6,7,8,9,10,11]
magnuna=0

"""
takkar = [
    Pin(10, Pin.IN, Pin.PULL_UP),
    Pin(11, Pin.IN, Pin.PULL_UP),
    Pin(12, Pin.IN, Pin.PULL_UP)
]
led = [
    Pin(15, Pin.OUT, value=0),
    Pin(16, Pin.OUT, value=0),
    Pin(17, Pin.OUT, value=0),
    Pin(18, Pin.OUT, value=0),
]
"""
print("Velkomin í leikinn okkar")
#Led alltaf on
money =1500
while True: #manneksjan
    print(f"{money}ISK")
    for i in range (2):
        
        nuna = choice(spil)
        print(f"Þú fégst  {nuna}")
        magnuna += nuna
        print(magnuna)
    if magn ==22:
            print("Þú vanst")
            break
        
    elif magnuna >=23:
        print(f"Þú tappaðir ): {money}")
        break
    
