
import os

import sys
import time
from threading import Thread
import importlib.util
from gpiozero import LED as GPIO
from gpiozero import MCP3008, Button
from gpiozero import TonalBuzzer
from gpiozero.tones import Tone


CURRENT_THRESHOLD = 0.5
REVERSE_TIME = 0.5

current_pin = MCP3008(1)
motor_positive = GPIO(23)
button = Button(25)

print(((current_pin.value*3.35)-2.4)/0.066)

