import sys
import math
import time
import datetime
import random
import traceback
import threading
import os
import socket

sys.path.append(os.path.join(os.path.dirname(__file__), '../../..'))

from xarm.wrapper import XArmAPI

ip="192.168.1.204"
arm = XArmAPI(ip)
arm.motion_enable(enable=True)
arm.set_mode(0)
arm.set_state(state=0)

#SAFE POSITIONS
x2_k1=0
y2_k1=0
arm.set_servo_angle(angle=[4.4, -50.8, -79.3, 1.1, 88.1, 4], speed=20, mvacc=500, wait=True)
arm.set_cgpio_digital(0, 0, delay_sec=0)

#SAFE POSITION
arm.set_servo_angle(angle=[4.4, -50.8, -79.3, 1.1, 88.1, 4], speed=20, mvacc=500, wait=True)

#PICK POSITION
arm.set_servo_angle(angle=[-16.2, -28.7, -71.8, 5.6, 102.6, -19.2], speed=20, mvacc=500, wait=True)
arm.set_cgpio_digital(0, 0, delay_sec=0)

#PICK1
arm.set_servo_angle(angle=[-4.2, -32.7, -45.4, -5.2, 78.1, -5.4], speed=20, mvacc=500, wait=True)
arm.set_cgpio_digital(0, 1, delay_sec=0)
arm.set_servo_angle(angle=[-3.9, -26.9, -67.4, -5.4, 96.8, -6], speed=20, mvacc=500, wait=True)

#SAFE POSITION
arm.set_servo_angle(angle=[4.4, -50.8, -79.3, 1.1, 88.1, 4], speed=20, mvacc=500, wait=True)

#PLACE1
arm.set_servo_angle(angle=[101, 18.8, -47.5, -72.2, 79.9, 150.2], speed=20, mvacc=500, wait=True)
arm.set_cgpio_digital(0, 0, delay_sec=0)

#SAFE POSITION
arm.set_servo_angle(angle=[4.4, -50.8, -79.3, 1.1, 88.1, 4], speed=20, mvacc=500, wait=True)

#PICK2
arm.set_servo_angle(angle=[-9.2,-46.6, -40, -3.3, 88.6, -13], speed=20, mvacc=500, wait=True)
arm.set_cgpio_digital(0, 1, delay_sec=0)
arm.set_servo_angle(angle=[-6.4, -32.8, -81.3, -3.4, 116.2, -13], speed=20, mvacc=500, wait=True)

#SAFE POSITION
arm.set_servo_angle(angle=[4.4, -50.8, -79.3, 1.1, 88.1, 4], speed=20, mvacc=500, wait=True)

#PLACE2
arm.set_servo_angle(angle=[103.3, 10.1, -22.1, -73.8, 80.2, 167.4], speed=20, mvacc=500, wait=True)
arm.set_cgpio_digital(0, 0, delay_sec=0)

#SAFE POSITION
arm.set_servo_angle(angle=[4.4, -50.8, -79.3, 1.1, 88.1, 4], speed=20, mvacc=500, wait=True)

#PICK3
arm.set_servo_angle(angle=[-8.5, 26.4, -69.3, -9.4, 112.3, -7.8], speed=20, mvacc=500, wait=True)
arm.set_cgpio_digital(0, 1, delay_sec=0)
arm.set_servo_angle(angle=[-10.1, 16.5, -85.6, -11.2, 141.9, -13.2], speed=20, mvacc=500, wait=True)

#SAFE POSITION
arm.set_servo_angle(angle=[4.4, -50.8, -79.3, 1.1, 88.1, 4], speed=20, mvacc=500, wait=True)

#PLACE3
arm.set_servo_angle(angle=[70.9, -12.9, -20.8, 2.5, 40.1, -20.4], speed=20, mvacc=500, wait=True)
arm.set_cgpio_digital(0, 0, delay_sec=0)

#SAFE POSITION
arm.set_servo_angle(angle=[4.4, -50.8, -79.3, 1.1, 88.1, 4], speed=20, mvacc=500, wait=True)

#PICK4
arm.set_servo_angle(angle=[-25.8, -28.6, -54.1, 0.5, 86.7, -25.9], speed=20, mvacc=500, wait=True)
arm.set_cgpio_digital(0, 1, delay_sec=0)
arm.set_servo_angle(angle=[-23.7, -20.6, -83.4, -3.8, 106.3, -27.3], speed=20, mvacc=500, wait=True)

#SAFE POSITION
arm.set_servo_angle(angle=[4.4, -50.8, -79.3, 1.1, 88.1, 4], speed=20, mvacc=500, wait=True)

#PLACE4
arm.set_servo_angle(angle=[27.8, 58.3, -127.3, 25.6, 119, -63.1], speed=20, mvacc=500, wait=True)
arm.set_cgpio_digital(0, 0, delay_sec=0)

#SAFE POSITION
arm.set_servo_angle(angle=[4.4, -50.8, -79.3, 1.1, 88.1, 4], speed=20, mvacc=500, wait=True)
