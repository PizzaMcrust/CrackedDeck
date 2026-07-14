# import serial
# import pyaudio
# import __main__ as main  # Use the same serial connection from main.py 
# def arduino_mic():
#     RATE = 8000
#     CHUNK = 256

#     p = pyaudio.PyAudio()

#     stream = p.open(format=pyaudio.paUInt8,
#                     channels=1,
#                     rate=RATE,
#                     output=True)

#     buffer = bytearray()

#     print("Arduino mic started...")

#     while True:

#         tag = main.ser.read(1)
#         if not tag:
#             continue

#         # expecting audio tag
#         if tag[0] != 0xAA:
#             continue

#         sample = main.ser.read(1)
#         if not sample:
#             continue

#         buffer += sample

#         if len(buffer) >= CHUNK:
#             stream.write(bytes(buffer))
#             buffer.clear()