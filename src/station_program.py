import sys
import time
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '../../..'))

from xarm.wrapper import XArmAPI
from xarm.tools import utils

ip = "192.168.1.204"
arm = XArmAPI(ip)
arm.motion_enable(enable=True)
arm.set_mode(0)
arm.set_state(state=0)


def plcSignal():
    start_time = time.time()
    beginFred = 0
    while beginFred != 1:
        if arm.get_cgpio_digital(1)[1] == 0:
            beginFred = 1

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')},",
          f"Elapsed Time: {elapsed_time:.4f} seconds")


def robotArm(angles, speed=20, mvacc=500):
    start_time = time.time()
    arm.set_servo_angle(angle=angles, speed=speed, mvacc=mvacc, wait=True)
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')},",
          f"Elapsed Time: {elapsed_time:.4f} seconds")


def safePosition():
    start_time = time.time()
    angles = [6.5, -23.3, -87.2, 1.1, 112.5, 4]
    arm.set_servo_angle(angle=angles, speed=20, mvacc=500, wait=True)
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Safe Position - Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds")


def pickPosition():
    start_time = time.time()
    angles = [-9.6, -29.4, -72.1, -0.4, 102.2, -11.1]
    arm.set_servo_angle(angle=angles, speed=20, mvacc=500, wait=True)
    arm.set_cgpio_digital(0, 0, delay_sec=0)
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Pre Pick Position - Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds")


def pickPositionFixture():
    start_time = time.time()
    angles = [90.6, -8.8, -41.7, 0.5, 50.1, -0.5]
    arm.set_servo_angle(angle=angles, speed=20, mvacc=500, wait=True)
    arm.set_cgpio_digital(0, 0, delay_sec=0)
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Fixture Pre Pick Position - Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds")


def safePositionFixture():
    start_time = time.time()
    angles = [49.5, 6.5, -70.3, 0.6, 64, -40.7]
    arm.set_servo_angle(angle=angles, speed=20, mvacc=500, wait=True)
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Safe Position Fixture - Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds")


def phase1(): #THIS PHASE IS FOR ONE OF THE LARGE ALUMINIUM PROFILES
    #SAFE POSITION
    Start=time.time()
    safePosition()

    # PICK POSITION
    pickPosition()

    #PICK1
    robotArm([-2.1, 4.6, -90.5, -0.6, 115.4, -5.4])
    robotArm([-2, 56.9, -120.2, 0.5, 151.7, -1.7])
    robotArm([-2.3, 47, -99.3, 0.7, 140.7, -1.9])
    arm.set_cgpio_digital(0, 1, delay_sec=0)
    robotArm([-2.4, 45.6, -101.3, 0.7, 145.5, -1.9])

    #SAFE POSITION
    safePosition()

    #PLACE1
    robotArm([46.8, 20.5, -66.2, -0.7, 46.3, -45.1])
    robotArm([46.4, 26.5, -65.5, 1.1, 39, -42.9])
    robotArm([47.7, 29, -67.9, 1.1, 38.8, -42.9])
    arm.set_cgpio_digital(0,0,delay_sec=0)
    arm.set_pause_time(2)
    robotArm([46.5, 21, -65.9, 1.1, 44.5, -42.9])
    robotArm([58.1, 48.9, -107.3, 53.8, 54.1])
    robotArm([58.1, 52.3, -107.2, 3, 49.7, 51.7])
    robotArm([56.8, 46, -95, 4.5, 41.3, 51.2])
    robotArm([58.1, 48.9, -107.3, 53.8, 54.1])

    Stop=time.time()
    elapsed_time=Stop-Start
    print(f"========Phase 1: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds========")


def phase2(): #THIS PHASE IS FOR ONE OF THE LARGE ALUMINIUM PROFILES
    #SAFE POSITION
    Start=time.time()
    safePosition()

    #PICK POSITION
    pickPosition()

    #PICK2
    robotArm([-2.2, 12, -83, -0.9, 122, 2.5])
    robotArm([-1, 27.1, -73.1, -1.7, 129.1, -2.4])
    arm.set_cgpio_digital(0, 1, delay_sec=0) #esto es pa agarrar
    robotArm([-1, 19.6, -75.3, -1.7, 135, -2.5])

    #SAFE POSITION
    safePosition()

    #PLACE2
    robotArm([61, -6.7, -49.4, -0.5, 53.2, -28.4])
    robotArm([62.3, 8.8, -44.4, 3.8, 29.9, -29.5])
    robotArm([60.5, 8.5, -35.2, 3.8, 19.5, -32.5])
    robotArm([60.5, 9.5, -35.4, 3.7, 17.6, -35])

    arm.set_cgpio_digital(0, 0, delay_sec=0)

    arm.set_pause_time(2) #timer de espera
    robotArm([59.3, 3, -36.9, 3.8, 29.8, -33.5])
    robotArm([71.5, 44.6, -102.1, -2.4, 57.7, -105.5])
    robotArm([68, 37.4, -81.3, 5.3, 42.5, -115])
    robotArm([71.5, 44.6, -102.1, -2.4, 57.7, -105.5])

    Stop=time.time()
    elapsed_time=Stop-Start
    print(f"========Phase 2: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds========")


def phase3(): #THIS PHASE IS FOR THE SMALL ALUMINIUM PROFILE
    #SAFE POSITION
    Start=time.time()
    safePosition()

    #PICK POSITION
    pickPosition()

    #PICK3
    robotArm([-6.8, 40.8, -98.1, -1.5, 122.3, -182.3])
    robotArm([-6.6, 49, -86.8, -1.5, 125.7, -182.3])
    arm.set_cgpio_digital(0, 1, delay_sec=0)
    robotArm([-7, 46, -88.8, -0.8, 132.4, -179.8])
    #SAFE POSITION
    safePosition()

    #PLACE3
    robotArm([64.7, 20.1, -78.8, 2.6, 53.9, 64.5])
    robotArm([63.9, 33.1, -85.6, 1.5, 53.6, 66.6])
    robotArm([65.3, 35.1, -83.7, .5, 50, 65.3])
    robotArm([64.7, 37.1, -83.6, 7.4, 50, 59.3])

    arm.set_cgpio_digital(0, 0, delay_sec=0)
    arm.set_pause_time(2)
    robotArm([65.8, 33.1, -88.9, 0.3, 58.9, 62.3])
    robotArm([76.2, 25.6, -71.3, -1.6, 45, -12.5])
    robotArm([76.1, 28.9, -70, -1.5, 40.3, -11.4,])
    robotArm([70.8, 30.5, -70.9, -1.5, 36, -17.2])
    robotArm([73.9, 26.4, -72, -1.6, 45, -18.4])

    Stop=time.time()
    elapsed_time=Stop-Start
    print(f"========Phase 3: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds========")


def phase4(): #THIS PHASE IS FOR THE MDF
    #SAFE POSITION
    Start=time.time()
    safePosition()

    #PICK POSITION
    pickPosition()

    #PICK4
    robotArm([-39, -79.6, -6.1, 90.5, 37.2, -89.6])
    robotArm([-32.3, -74, -3.6, 109.7, 31.6, -105])
    arm.set_cgpio_digital(0, 1, delay_sec=0)

    #SAFE POSITION
    #safePosition()

    #PLACE4
    robotArm([15.3, 27.1, -109.1, 21.1, 128.3, 98.4])
    robotArm([11, 65.8, -105, 15.5, 132.6, 101.2])
    arm.set_cgpio_digital(0, 0, delay_sec=0)

    #RUTINA DE AJUSTE
    robotArm([8.4, 67.9, -108.6, 13, 133.3, 94.8])
    robotArm([8.5, -9.7, -40.9, 2.6, 53.7, 8.3])


    robotArm([44.1, 34.3, -76.5, 2.6, 41.4, 41.4])
    robotArm([45.7, 32.9, -74.2, 2.6, 44.1, 37.2])
    robotArm([35.9, 19.5, -51.4, 2.6, 31.9, 33.5])
    Stop=time.time()
    elapsed_time=Stop-Start
    print(f"========Phase 4: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds========")


def phaseFixture1():
    #SAFE POSITION
    Start=time.time()
    safePosition()

    #PICK POSITION
    pickPositionFixture()

    #PICK
    robotArm([85.8, -7.7, -27.5, 2.8, 33.5, -6.3])
    robotArm([85.9, -4.6, -27.3, 2.9, 30.2, -6.5])
    arm.set_cgpio_digital(0, 1, delay_sec=0)
    robotArm([85.8, -7.7, -27.5, 2.8, 33.5, -6.3])

    #SAFE POSITION FIXTURE
    safePositionFixture()

    #POSICIONAMIENTO ANGULO
    robotArm([28.1, -5.7, -43.2, -4.1, 48.9, -62.6])
    robotArm([30.8, 7.3, -41.3, -4.2, 33.3, -57.5])
    arm.set_cgpio_digital(0, 0, delay_sec=0)
    arm.set_pause_time(2)
    Stop=time.time()
    elapsed_time=Stop-Start
    print(f"======== Phase Fixture 1: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds ========")


def phaseFixture2():
    #SAFE POSITION
    Start=time.time()
    safePosition()

    #PICK POSITION
    pickPositionFixture()

    #PICK4
    robotArm([87.2, 0.5, -40, -2, 38.9, -3.7])
    robotArm([87.2, 4.6, -39, -0.2, 34.9, -3.4])
    arm.set_cgpio_digital(0, 1, delay_sec=0)
    robotArm([87.2, 0.5, -40, -2, 38.9, -3.7])

    #SAFE POSITION FIXTURE
    safePositionFixture()

    #POSICIONAMIENTO ANGULO
    robotArm([28.1, -5.7, -43.2, -4.1, 48.9, -62.6])
    robotArm([28.8, 7.3, -39.6, 0.2, 30.9, -65.5])
    arm.set_cgpio_digital(0, 0, delay_sec=0)
    arm.set_pause_time(2)

    #SAFE POSITION
    safePosition()
    Stop=time.time()
    elapsed_time=Stop-Start
    print(f"========Phase Fixture 2: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds========")


def phaseFixture3():
    #SAFE POSITION
    Start=time.time()
    safePosition()

    #PICK POSITION
    pickPositionFixture()

    #PICK4
    robotArm([87.5, 9.9,-50.7, 0.3, 40.3, -4.6])
    robotArm([87.4, 13, -50.7, 0.3, 38.4, -5])
    arm.set_cgpio_digital(0, 1, delay_sec=0)
    robotArm([87.5, 9.9,-50.7, 0.3, 40.3, -4.6])

    #SAFE POSITION FIXTURE
    safePositionFixture()

    #PLACE FIXTURE 3
    robotArm([53.2, 48.4, -116.2, -4.3, 66.1, -127.6])
    robotArm([53, 54.5, -116.2, 3.5, 60, -131])
    arm.set_cgpio_digital(0, 0, delay_sec=0)
    arm.set_pause_time(2)


    #SAFE POSITION
    safePosition()
    Stop=time.time()
    elapsed_time=Stop-Start
    print(f"========Phase Fixture 3: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds========")


def phaseFixture4():
    #SAFE POSITION
    Start=time.time()
    safePositionFixture()

    #PICK POSITION
    pickPositionFixture()

    #PICK4
    robotArm([95.6, 11.6, -53, 4.7, 41.3, -0.1])
    robotArm([96.6, 11.7, -49, 0.6, 36, 2.9])
    arm.set_cgpio_digital(0, 1, delay_sec=0)
    robotArm([95.6, 11.6, -53, 4.7, 41.3, -0.1])

    #SAFE POSITION FIXTURE
    safePositionFixture()

    #PLACE FIXTURE 4
    robotArm([72.2, 26.2, -77.9, -1.6, 51.1, 69])
    robotArm([73.4, 33.5, -78.1, 3.6, 45.9, 73])
    arm.set_cgpio_digital(0, 0, delay_sec=0)
    arm.set_pause_time(2)
    robotArm([72.2, 26.2, -77.9, -1.6, 51.1, 69])

    #SAFE POSITION
    safePosition()
    Stop=time.time()
    elapsed_time=Stop-Start
    print(f"========Phase Fixture 4: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds========")


def phaseFixture5():
    #SAFE POSITION
    Start=time.time()
    safePositionFixture()

    #PICK POSITION
    pickPositionFixture()

    #PICK4
    robotArm([97.4, 1.7, -39.8, 0.5, 37, 3.9])
    robotArm([97.4, 4.6, -39.8, 0.5, 34.3, 4])
    arm.set_cgpio_digital(0, 1, delay_sec=0)
    robotArm([97.4, 1.7, -39.8, 0.5, 37, 3.9])

    #SAFE POSITION FIXTURE
    safePositionFixture()

    #PLACE FIXTURE 5
    robotArm([45.7, -28.6, -12.1, -0.7, 39.1, -45.5])
    robotArm([46.7, -22.9, -9, -1, 31, -44.3])
    arm.set_cgpio_digital(0, 0, delay_sec=0)
    arm.set_pause_time(2)

    #SAFE POSITION
    #safePosition()
    Stop=time.time()
    elapsed_time=Stop-Start
    print(f"========Phase Fixture 5: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds========")


def phaseFixture6():
    #SAFE POSITION
    Start=time.time()
    safePositionFixture()

    #PICK POSITION
    pickPositionFixture()

    #PICK4
    robotArm([98.1, -6.5, -29.8, 0.5, 35.3, 7.6])
    robotArm([98.1, -3.8, -29.9, 0.5, 33.3, 7.3])
    arm.set_cgpio_digital(0, 1, delay_sec=0)
    robotArm([98.1, -6.5, -29.8, 0.5, 35.3, 7.6])

    #SAFE POSITION FIXTURE
    safePositionFixture()

    #PLACE FIXTURE 6
    robotArm([45.7, -28.6, -12.1, -0.7, 39.1, -45.5])
    robotArm([46.7, -22.9, -9, -1, 31, -44.3])
    arm.set_cgpio_digital(0, 0, delay_sec=0)
    arm.set_pause_time(2)

    #SAFE POSITION
    safePosition()
    Stop=time.time()
    elapsed_time=Stop-Start
    print(f"========Phase Fixture 6: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds========")


def PhaseA():
    start_time = time.time()
    arm.set_cgpio_digital(3,0,delay_sec=0)#phase1()#DONE
    phase1()
    phase2()#DONE
    phase3()#DONE
    phase4()#DONE
    arm.set_cgpio_digital(3,1,delay_sec=0)
    arm.set_pause_time(1)

    arm.set_cgpio_digital(3,0,delay_sec=0)
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"\n******Tiempo total Fase A: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds******")


def PhaseB():
    start_time = time.time()
    phaseFixture1()#MISSING PLACE
    phaseFixture2()#MISSING PLACE
    phaseFixture3()#MISSING PLACE
    phaseFixture4()#MISSING PLACE
    phaseFixture5()#MISSING PLACE
    phaseFixture6()#MISSING PLACE

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"\n******Tiempo total: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds******")


def vision():
    arm.set_pause_time(4)
    start_time = time.time()

    arm.set_cgpio_digital(7,0,delay_sec=0)
    beginFred = 0
    while beginFred != 1:
        if arm.get_cgpio_digital(2)[1] == 0:
            beginFred = 1

    #POSICION 1
    robotArm([72.9, -4.8, -51.8, 2.5, 57.1, 68.4])

    arm.set_cgpio_digital(2, 0, delay_sec=0)
    arm.set_cgpio_digital(2, 1, delay_sec=0)
    arm.set_pause_time(3)
    arm.set_cgpio_digital(2, 0, delay_sec=0)

    #POSICION 2
    robotArm([66.5, -28.6, -30.2, 2.3, 59.5, 62.1])
    arm.set_cgpio_digital(2, 0, delay_sec=0)
    arm.set_cgpio_digital(2, 1, delay_sec=0)
    arm.set_pause_time(3)
    arm.set_cgpio_digital(2, 0, delay_sec=0)

    #POSICION 3
    robotArm([46.5, -10.6, -45.9, 2, 57.9, 42.4])
    arm.set_cgpio_digital(2, 0, delay_sec=0)
    arm.set_cgpio_digital(2, 1, delay_sec=0)
    arm.set_pause_time(3)
    arm.set_cgpio_digital(2, 0, delay_sec=0)

    #POSICION 4
    robotArm([56.6, 6.4, -65.1, 2.2, 59.7, 52.4])
    arm.set_cgpio_digital(2, 0, delay_sec=0)
    arm.set_cgpio_digital(2, 1, delay_sec=0)
    arm.set_pause_time(3)
    arm.set_cgpio_digital(2, 0, delay_sec=0)

    #POSICION 5
    robotArm([66.8, 23.2, -88, 2.2, 65.4, 62.8])
    arm.set_cgpio_digital(2, 0, delay_sec=0)
    arm.set_cgpio_digital(2, 1, delay_sec=0)
    arm.set_pause_time(3)
    arm.set_cgpio_digital(2, 0, delay_sec=0)


    #POSICION 6
    robotArm([74.4, 17.9, -80.3, 2.3, 62.7, 70.2])
    arm.set_cgpio_digital(2, 0, delay_sec=0)
    arm.set_cgpio_digital(2, 1, delay_sec=0)
    arm.set_pause_time(3)
    arm.set_cgpio_digital(2, 0, delay_sec=0)

    #señal end
    arm.set_cgpio_digital(7,1,delay_sec=0)
    arm.set_cgpio_digital(7,0,delay_sec=0)
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}"
          f", Elapsed Time: {elapsed_time:.4f} seconds")


#OUTPUT LOGGER
class outputLogger:
    def __init__(self, logFile):
        self.log_file = logFile
        self.stdout = sys.stdout
        self.log = open(self.log_file, 'w')

    def __enter__(self):
        sys.stdout = self.log

    def __exit__(self, exc_type, exc_value, traceback):
        sys.stdout = self.stdout
        self.log.close()


# SAFE POSITIONS
x2_k1 = 0
y2_k1 = 0
arm.set_cgpio_digital(0, 0, delay_sec=0)


if __name__ == "__main__":
    log_file = "output.txt"

    with outputLogger(log_file):
        start_time = time.time()

        plcSignal()
        PhaseA()
        PhaseB()
        vision()

        end_time = time.time()
        elapsed_time = end_time - start_time
        print(f"Tiempo total: {time.strftime('%Y-%m-%d %H:%M:%S')}"
              f", Elapsed Time: {elapsed_time:.4f} seconds")

    print("All timestamps were saved in the output.txt file")
