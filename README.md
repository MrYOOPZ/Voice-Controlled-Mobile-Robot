# Voice-Controlled Mobile Robot for Harvesting Assistant in a Greenhouse Environment

🌐 **Language:** [🇬🇧 English](#-english) | [🇮🇩 Bahasa Indonesia](#-bahasa-indonesia)

---

## 🇬🇧 English

This project is the development of a voice-controlled mobile robot designed as an assistant for harvesting activities in a greenhouse environment. The robot uses speech recognition technology as the command interface to control its movement, helping with mobility during harvesting. The system is equipped with an ultrasonic sensor to detect and avoid obstacles, and an ESP32 microcontroller as the central controller. This development aims to deliver a robotics solution that supports the efficiency and ease of agricultural activities through automation technology.

### 🎬 Demo Video

<!-- Replace VIDEO_ID with your YouTube ID, or drag and drop an .mp4 file here in the GitHub editor -->
[![AI Render Video](https://img.youtube.com/vi/VIDEO_ID/maxresdefault.jpg)](https://www.youtube.com/watch?v=VIDEO_ID)

> 📌 *The AI-rendered video will be added here.*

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

![3D View](docs/images/robot-3d-view.png)

**Front View**

![Front View](docs/images/robot-front-view.png)

**PCB**

![PCB](docs/images/pcb-3d-view.png)

**Wiring Diagram**

<!-- Add your wiring image as docs/images/wiring-diagram.png -->
![Wiring Diagram](docs/images/wiring-diagram.png)

> 📌 *The wiring diagram will be added here.*

### 🗣️ Voice Commands

| Command | Action |
|---|---|
| *(fill in, e.g. "forward")* | Robot moves forward |
| *(fill in, e.g. "backward")* | Robot moves backward |
| *(fill in, e.g. "left")* | Robot turns left |
| *(fill in, e.g. "right")* | Robot turns right |
| *(fill in, e.g. "stop")* | Robot stops |

### 📄 License

Choose a license for this project (e.g. MIT) and add a `LICENSE` file.

---

## 🇮🇩 Bahasa Indonesia

Proyek ini merupakan pengembangan robot mobile berbasis kendali suara yang dirancang sebagai asisten dalam kegiatan panen di lingkungan greenhouse. Robot menggunakan teknologi pengenalan suara sebagai media perintah untuk mengendalikan pergerakan robot, sehingga dapat membantu proses mobilisasi selama kegiatan panen. Sistem ini dilengkapi dengan sensor ultrasonik untuk mendeteksi dan menghindari hambatan serta mikrokontroler ESP32 sebagai pusat pengendalian sistem. Pengembangan ini bertujuan menghadirkan solusi robotika yang dapat mendukung efisiensi dan kemudahan aktivitas pertanian berbasis teknologi otomatisasi.

### 🎬 Video Demo

<!-- Ganti VIDEO_ID dengan ID YouTube, atau tarik-lepas file .mp4 ke sini di editor GitHub -->
[![Video Render AI](https://img.youtube.com/vi/VIDEO_ID/maxresdefault.jpg)](https://www.youtube.com/watch?v=VIDEO_ID)

> 📌 *Video render AI akan ditambahkan di sini.*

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

![Tampak 3D](docs/images/robot-3d-view.png)

**Tampak Depan**

![Tampak Depan](docs/images/robot-front-view.png)

**PCB**

![PCB](docs/images/pcb-3d-view.png)

**Diagram Wiring Kabel**

<!-- Tambahkan gambar wiring sebagai docs/images/wiring-diagram.png -->
![Diagram Wiring](docs/images/wiring-diagram.png)

> 📌 *Gambar wiring kabel akan ditambahkan di sini.*

### 🗣️ Perintah Suara

| Perintah | Aksi |
|---|---|
| *(isi, mis. "maju")* | Robot bergerak maju |
| *(isi, mis. "mundur")* | Robot bergerak mundur |
| *(isi, mis. "kiri")* | Robot berbelok ke kiri |
| *(isi, mis. "kanan")* | Robot berbelok ke kanan |
| *(isi, mis. "berhenti")* | Robot berhenti |

### 📄 Lisensi

Tentukan lisensi proyek ini (mis. MIT) dan tambahkan file `LICENSE`.
