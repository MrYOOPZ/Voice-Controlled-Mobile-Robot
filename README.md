# Voice-Controlled Mobile Robot for Harvesting Assistant in a Greenhouse Environment

🌐 **Language:** [English](#-english) | [Bahasa Indonesia](#-bahasa-indonesia)

---

## English

This project is the development of a voice-controlled mobile robot designed as an assistant for harvesting activities in a greenhouse environment. The robot uses speech recognition technology as the command interface to control its movement, helping with mobility during harvesting. The system is equipped with an ultrasonic sensor to detect and avoid obstacles, and an ESP32 microcontroller as the central controller. This development aims to deliver a robotics solution that supports the efficiency and ease of agricultural activities through automation technology.

### 🎬 Demo Video

[![AI Render Video](https://img.youtube.com/vi/VIDEO_ID/maxresdefault.jpg)](https://www.youtube.com/watch?v=VIDEO_ID)

### ✨ Features

- Robot movement control via voice commands
- Obstacle detection and avoidance using an ultrasonic sensor
- Dual-microcontroller design: ESP32-C3 Super Mini (voice input) and ESP32-S2 Mini (sensor and motor control), linked over UART
- Two-wheel drive with geared DC motors
- Battery powered, so it can move freely inside the greenhouse

### 🧩 Components and Pin Mapping

**ESP32-C3 Super Mini**

| Component | ESP32 Pin | Component Pin |
|---|---|---|
| INMP441 (microphone) | GPIO 2 | SCK |
| | GPIO 1 | WS |
| | GPIO 3 | SD |
| | GND / 3.3V | L/R |
| ESP32-S2 Mini (UART) | GPIO 20 | RX |
| | GPIO 21 | TX |

**ESP32-S2 Mini**

| Component | ESP32 Pin | Component Pin |
|---|---|---|
| HC-SR04 (ultrasonic) | GPIO 1 | TRIG |
| | GPIO 2 | ECHO |
| L293D (motor driver) | GPIO 3 | PWM 1 (Enable 1) |
| | GPIO 5 | IN1 |
| | GPIO 9 | IN2 |
| | GPIO 13 | PWM 2 (Enable 2) |
| | GPIO 12 | IN3 |
| | GPIO 11 | IN4 |
| ESP32-C3 Super Mini (UART) | GPIO 17 | RX |
| | GPIO 18 | TX |

### 🖼️ Design

**3D View**

<img width="813" height="545" alt="3D View" src="https://github.com/user-attachments/assets/8dd567aa-93ef-49b4-b99f-93a0c7c237be" />


**Front View**

<img width="990" height="466" alt="Front View" src="https://github.com/user-attachments/assets/b490914f-7edb-4f96-b1e7-8a18bdd2ad9c" />


**PCB**

<img width="578" height="368" alt="3D View PCB" src="https://github.com/user-attachments/assets/b394b95b-9c17-462c-9c4b-2e5297d55d34" />


**Wiring Diagram**

<img width="760" height="563" alt="Wiring" src="https://github.com/user-attachments/assets/6a8c7170-985b-488e-91f6-68f44ed0717b" />

### 🗣️ Voice Commands

| Command | Action |
|---|---|
| "forward" | Robot moves forward |
| "backward" | Robot moves backward |
| "left" | Robot turns left |
| "right" | Robot turns right |
| "stop" | Robot stops |


----------------------------------------------------------------------------------------------------------------------------


## 🇮🇩 Bahasa Indonesia

Proyek ini merupakan pengembangan robot mobile berbasis kendali suara yang dirancang sebagai asisten dalam kegiatan panen di lingkungan greenhouse. Robot menggunakan teknologi pengenalan suara sebagai media perintah untuk mengendalikan pergerakan robot, sehingga dapat membantu proses mobilisasi selama kegiatan panen. Sistem ini dilengkapi dengan sensor ultrasonik untuk mendeteksi dan menghindari hambatan serta mikrokontroler ESP32 sebagai pusat pengendalian sistem. Pengembangan ini bertujuan menghadirkan solusi robotika yang dapat mendukung efisiensi dan kemudahan aktivitas pertanian berbasis teknologi otomatisasi.

### 🎬 Video Demo

https://github.com/user-attachments/assets/6102f22b-dbdc-4a3e-9741-276043b28978

### ✨ Fitur

- Kendali gerak robot melalui perintah suara
- Deteksi dan penghindaran hambatan dengan sensor ultrasonik
- Desain dua mikrokontroler: ESP32-C3 Super Mini (input suara) dan ESP32-S2 Mini (kendali sensor dan motor), terhubung lewat UART
- Penggerak dua roda dengan motor DC gearbox
- Catu daya baterai, sehingga mobile di area greenhouse

### 🧩 Komponen dan Pemetaan Pin

**ESP32-C3 Super Mini**

| Komponen | Pin ESP32 | Pin Komponen |
|---|---|---|
| INMP441 (mikrofon) | GPIO 2 | SCK |
| | GPIO 1 | WS |
| | GPIO 3 | SD |
| | GND / 3,3V | L/R |
| ESP32-S2 Mini (UART) | GPIO 20 | RX |
| | GPIO 21 | TX |

**ESP32-S2 Mini**

| Komponen | Pin ESP32 | Pin Komponen |
|---|---|---|
| HC-SR04 (ultrasonik) | GPIO 1 | TRIG |
| | GPIO 2 | ECHO |
| L293D (driver motor) | GPIO 3 | PWM 1 (Enable 1) |
| | GPIO 5 | IN1 |
| | GPIO 9 | IN2 |
| | GPIO 13 | PWM 2 (Enable 2) |
| | GPIO 12 | IN3 |
| | GPIO 11 | IN4 |
| ESP32-C3 Super Mini (UART) | GPIO 17 | RX |
| | GPIO 18 | TX |

### 🖼️ Desain

**Tampak 3D**

<img width="813" height="545" alt="3D View" src="https://github.com/user-attachments/assets/8bdc1945-b0d2-419e-9b52-e5aa4b1c93d3" />

**Tampak Depan**

<img width="990" height="466" alt="Front View" src="https://github.com/user-attachments/assets/d1d30645-5ff5-4f3b-9696-74ec048f2ac3" />

**PCB**

<img width="578" height="368" alt="3D View PCB" src="https://github.com/user-attachments/assets/0ec20fc4-2e7c-4b43-9dc0-113966d0d02f" />

**Diagram Wiring Kabel**

<img width="760" height="563" alt="Wiring" src="https://github.com/user-attachments/assets/9df482c9-8279-4faa-aca0-0078546cf879" />

### 🗣️ Perintah Suara

| Perintah | Aksi |
|---|---|
| "maju" | Robot bergerak maju |
| "mundur" | Robot bergerak mundur |
| "kiri" | Robot berbelok ke kiri |
| "kanan" | Robot berbelok ke kanan |
| "berhenti" | Robot berhenti |
