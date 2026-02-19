import serial
from serial import Serial
import time

def light_on_off(i):
    serialcomm = serial.Serial('COM8', 9600)
    serialcomm.timeout = 1
    print('############')
    print(i)
    print('############')

    print(i.encode())
    serialcomm.write(i.encode())

    time.sleep(10)

    print('################')
    print(serialcomm.readline().decode('ascii'))
    print('############')
    serialcomm.close()


light_on_off(x)