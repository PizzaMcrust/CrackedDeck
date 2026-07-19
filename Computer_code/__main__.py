import serial
from collections import deque
import time
import struct

#import Functions.micCode as micCode

ser = serial.Serial('COM3', 115200, timeout=1)  # Adjust 'COM3' to your Arduino's port
packet_format = "<BBBBB" 
packet_size = struct.calcsize(packet_format)

audio_buffer = deque(maxlen=500)
time.sleep(2)  # Wait for Arduino reset after opening port

##Board mode selection

Mode = 0

if Mode == 0:
    print("MonoBoard mode selected")
else:
    print("NumBoard mode selected")


while True:
    
    raw_data = ser.read(packet_size)

    if len(raw_data) == packet_size:
        # Unpack the raw bits into Python variables
        sof, audio, button, checksum, eof = struct.unpack(packet_format, raw_data)
        
        # Verify the sync bytes match your Arduino definitions
        if sof == 0xAA and eof == 0x0D:
            print(f"Audio Sample: {audio}, Button State: {button}")

            if not button:
                continue
            key = button
            key_char = chr(key)
            if Mode == 0:
                import Comp_MonoBoard
                Comp_MonoBoard.MonoBoard(key)
                print("Key Pressed:", key_char)
                

            elif Mode == 1:
                import Comp_NumBoard
                Comp_NumBoard.NumBoard(key)

