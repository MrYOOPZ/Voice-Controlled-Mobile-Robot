## Mr. YOOPZ Project 
## File receiving recordings from ESP32 

import os
import serial
import wave
import time

Nama = "Noise" # Name File 
# 1. folder Downloads/Suara
user_profile = os.environ.get('USERPROFILE') or os.environ.get('HOME')
save_folder = os.path.join(user_profile, 'Downloads', 'Suara')

if not os.path.exists(save_folder):
    os.makedirs(save_folder)
    print(f"Folder Suskes : {save_folder}")

# 2. Konfigurasi Serial
SERIAL_PORT = 'COM6' 
BAUD_RATE = 115200 # Serial 
DURASI_REKAM = 20  #Target recording duration (seconds)
SAMPLE_RATE = 16000 

filename = f"{Nama}_{int(time.time())}.wav"
filepath = os.path.join(save_folder, filename)

print(f"Start Record... Save to: {filepath}")

ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
raw_data = bytearray()

total_bytes = SAMPLE_RATE * 2 * DURASI_REKAM # 16-bit = 2 bytes per sample
start_time = time.time()


while len(raw_data) < total_bytes:
    if ser.in_waiting > 0:
        raw_data.extend(ser.read(ser.in_waiting))
    

    if time.time() - start_time > DURASI_REKAM + 2:
        print("\nWarning: Recording time has expired.")
        break

ser.close()

# 3. Save to format WAV 
if len(raw_data) > 0:
    with wave.open(filepath, 'wb') as wf:
        wf.setnchannels(1)        # Mono
        wf.setsampwidth(2)       # 16-bit (2 bytes)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(raw_data)
    print(f"Done! File safely saved to: {filepath} (Total bytes: {len(raw_data)})")
else:
    print("Save failed: No data received from ESP32 at all.")