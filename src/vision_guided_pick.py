import sys
import math
import time
import datetime
import random
import traceback
import threading
import os
import socket

try:
    from xarm.tools import utils
except:
    pass
from xarm import version
from xarm.wrapper import XArmAPI


def pprint(*args, **kwargs):
    try:
        stack_tuple = traceback.extract_stack(limit=2)[0]
        print('[{}][{}] {}'.format(time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(time.time())), stack_tuple[1], ' '.join(map(str, args))))
    except:
        print(*args, **kwargs)


HOST = "192.168.1.204"  # The server's hostname or IP address
PORT = 20000  # The port used by the server

# [reconstructed] Robot connection and Blockly-style runtime parameters. The
# report screenshots do not show this block; it follows the standard scaffold
# that UFACTORY Studio generates when exporting a Blockly program to Python,
# which this script was built on.
arm = XArmAPI(HOST)
arm.clean_warn()
arm.clean_error()
arm.motion_enable(True)
arm.set_mode(0)
arm.set_state(0)
time.sleep(1)

variables = {'contador': 0}
params = {'speed': 100, 'acc': 2000, 'angle_speed': 20, 'angle_acc': 500, 'events': {}, 'variables': variables, 'callback_in_thread': True, 'quit': False}


def receive_CAMdata():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        s.settimeout(10)
        s.sendall(b"cmd Online")
        s.sendall(b"cmd trigger")
        CAMdata = s.recv(24) #IMPORTANTE REVISAR EL TAMAÑO DEL STRING QUE SE ENVÍA PARA SELECCIONAR LOS BITES ADECUADOS

    print(f"Received2 {CAMdata!r}")

    str1 = CAMdata.decode('UTF-8')
    t=str1.split(" ")   #IMPORTANTE REVISAR CUAL ES EL CARACTER USADO PARA DELIMITAR CADA DATO
    x=float(t[0])
    y=float(t[1])
    r=float(t[2])
    # print(x)
    # print(y)
    # print(r)
    if(x == 0 and y == 0):
        print("Por favor colocar la pieza de manera apropiada.")
        sys.exit(1)
    return x,y,r


def move_piece(x_px,y_px, r):
    # Translation
    # px_to_mm 228:42
    x_mm = x_px * (42 / 466)
    y_mm = y_px * (42 / 466)

    offset_x = 874 * (42/466)
    offset_y = 379 * (42/466)
# 199, 259
    diff_x = x_mm - offset_x
    diff_y = y_mm - offset_y

    x_new = -449.2 - diff_y
    y_new = 508
    r_new = 1.9 + r

    print(diff_x)
    print(diff_y)
    print(r_new)
    arm.set_position(*[-449, 508, 119, -0.7, 1.3, r_new], speed=params['speed'], mvacc=params['acc'], radius=-1.0, wait=True)
    arm.set_pause_time(2)
    arm.set_position(*[x_new, y_new, 119, -0.7, 1.3, r_new], speed=params['speed'], mvacc=params['acc'], radius=-1.0, wait=True)

    y_new = 656.1 + diff_x
    arm.set_pause_time(2)
    arm.set_position(*[x_new, y_new, -26.4, -0.7, 1.3, r_new], speed=params['speed'], mvacc=params['acc'], radius=-1.0, wait=True)

    return x_new, y_new, r_new


# [reconstructed] Main routine. The camera locates the piece on the conveyor,
# the robot compensates position and rotation, grips it and palletizes it.
# The report documents that this cycle ran four times (contador 1 to 4, one
# per piece); its screenshots only show the branch for contador == 1, so the
# remaining branches are not reproduced here.
x, y, r = receive_CAMdata()
newX, newY, newR = move_piece(x, y, r)

if arm.error_code == 0 and not params['quit']:
    code = arm.set_cgpio_digital(0, 1, delay_sec=0)
    if code != 0:
        params['quit'] = True
        pprint('set_cgpio_digital, code={}'.format(code))
if arm.error_code == 0 and not params['quit']:
    code = arm.set_position(*[newX, newY, -26.4, -0.7, 1.3, newR], speed=params['speed'], mvacc=params['acc'], radius=-1.0, wait=True)
    if code != 0:
        params['quit'] = True
        pprint('set_position, code={}'.format(code))
if not params['quit']:
    params['variables']['contador'] += 1
if params['variables'].get('contador', 0) == 1:
    if arm.error_code == 0 and not params['quit']:
        code = arm.set_servo_angle(angle=[14.4, -24.4, -33.0, 0.1, 57.9, 11.8], speed=params['angle_speed'], mvacc=params['angle_acc'], wait=True)
        if code != 0:
            params['quit'] = True
            pprint('set_servo_angle, code={}'.format(code))
    if arm.error_code == 0 and not params['quit']:
        code = arm.set_position(*[87.9, 295.8, 92.6, 0.0, -0.5, 177.5], speed=params['speed'], mvacc=params['acc'], radius=-1.0, wait=True)
        if code != 0:
            params['quit'] = True
            pprint('set_position, code={}'.format(code))
    if arm.error_code == 0 and not params['quit']:
        code = arm.set_cgpio_digital(0, 0, delay_sec=0)
        if code != 0:
            params['quit'] = True
            pprint('set_cgpio_digital, code={}'.format(code))
