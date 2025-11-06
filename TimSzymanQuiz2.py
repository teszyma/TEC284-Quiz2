from gpiozero import PWMLED, Button
from time import sleep

COMMON_ANODE = False

#Set up LED pins
PIN_R = 16
PIN_G = 20
PIN_B = 21
led_r = PWMLED(PIN_R, frequency=1000)
led_g = PWMLED(PIN_G, frequency=1000)
led_b = PWMLED(PIN_B, frequency=1000)

#Set up button pins
PIN_BTN_R = 13
PIN_BTN_G = 19
PIN_BTN_B = 26
btn_r = Button(PIN_BTN_R, pull_up=True)
btn_g = Button(PIN_BTN_G, pull_up=True)
btn_b = Button(PIN_BTN_B, pull_up=True)

#update what LED pins are pressed
def update_leds():
    if btn_r.is_pressed:
        led_r.value= 1.0
    else:
        led_r.value = 0.0
        
    if btn_g.is_pressed:
        led_g.value= 1.0
    else:
        led_g.value = 0.0
        
    if btn_b.is_pressed:
        led_b.value= 1.0
    else:
        led_b.value = 0.0
        
print("Press buttons to control the RGB LED")

while True:
    update_leds()
    sleep(0.1)
        
