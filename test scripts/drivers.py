import os
import argparse
import cv2
import numpy as np
import sys
import importlib.util




#pip install gpiozero
#sudo raspi-config nonint do_spi 0
from gpiozero import LED as GPIO
from gpiozero import MCP3008, Button

import time


CURRENT_TRESHOLD = 2
REVERSE_TIME = 0.5

current = MCP3008(channel=1, clock_pin=11, mosi_pin=10, miso_pin=9, select_pin=8)
motor_positive = GPIO(23)
motor_negative = GPIO(24)
button = Button(25)


motor_negative.off()
motor_positive.off()
while(1):
    while (button.is_pressed):
        motor_positive.on()
    motor_positive.off()
    motor_negative.off()
