# This is a sample Python script.

# Press Umschalt+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
# https://esptool.spacehuhn.com/
from machine import Pin
import time

#define LED_PIN 23
led = Pin(23, Pin.OUT)
rel1 = Pin(16, Pin.OUT)
rel2 = Pin(17, Pin.OUT)

while True:
    #led.value(not led.value())
    rel1.value(not rel1.value())
    print("Blink!")
    time.sleep(0.5)
    rel2.value(not rel2.value())
    time.sleep(0.5)
