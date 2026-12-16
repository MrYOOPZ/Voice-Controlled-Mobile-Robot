import os
import serial
import wave
import time

Nama = "kanan"
# 1. Otomatis buat folder Downloads/Suara
user_profile = os.environ.get('USERPROFILE') or os.environ.get('HOME')
save_folder = os.path.join(user_profile, 'Downloads', 'Suara')

if not os.path.exists(save_folder):
    os.makedirs(save_folder)
    print(f"Folder berhasil dibuat: {save_folder}")

# 2. Konfigurasi Serial (Ganti 'COM3' sesuai port ESP32-C3 di laptopmu)
SERIAL_PORT = 'COM6' 
BAUD_RATE = 115200
DURASI_REKAM = 4  # Durasi rekam per file (detik)
SAMPLE_RATE = 16000

filename = f"{Nama}_{int(time.time())}.wav"
filepath = os.path.join(save_folder, filename)

print(f"Mulai merekam... Menyimpan ke: {filepath}")

ser = serial.Serial(SERIAL_PORT, BAUD_RATE)
raw_data = bytearray()

total_bytes = SAMPLE_RATE * 2 * DURASI_REKAM # 16-bit = 2 bytes per sample

while len(raw_data) < total_bytes:
    if ser.in_waiting > 0:
        raw_data.extend(ser.read(ser.in_waiting))

ser.close()

# 3. Simpan data ke format WAV
with wave.open(filepath, 'wb') as wf:
    wf.setnchannels(1)        # Mono
    wf.setsampwidth(2)       # 16-bit (2 bytes)
    wf.setframerate(SAMPLE_RATE)
    wf.writeframes(raw_data)

print(f"Selesai! File aman tersimpan di: {filepath}")