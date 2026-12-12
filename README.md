# Voice-Controlled Mobile Robot for Harvesting Assistant in a Greenhouse Environment

🌐 **Language / Bahasa:** [🇮🇩 Bahasa Indonesia](#-bahasa-indonesia) | [🇬🇧 English](#-english)

---

## 🇮🇩 Bahasa Indonesia

Proyek ini merupakan pengembangan robot mobile berbasis kendali suara yang dirancang sebagai asisten dalam kegiatan panen di lingkungan greenhouse. Robot menggunakan teknologi pengenalan suara sebagai media perintah untuk mengendalikan pergerakan robot, sehingga dapat membantu proses mobilisasi selama kegiatan panen. Sistem ini dilengkapi dengan sensor ultrasonik untuk mendeteksi dan menghindari hambatan serta mikrokontroler ESP32 sebagai pusat pengendalian sistem. Pengembangan ini bertujuan menghadirkan solusi robotika yang dapat mendukung efisiensi dan kemudahan aktivitas pertanian berbasis teknologi otomatisasi.

### 🎬 Video Demo

<!-- Ganti VIDEO_ID dengan ID video YouTube, atau tarik-lepas file .mp4 ke editor README di GitHub -->
[![Video Render AI](https://img.youtube.com/vi/VIDEO_ID/maxresdefault.jpg)](https://www.youtube.com/watch?v=VIDEO_ID)

> 📌 *Video render AI akan ditambahkan di sini.*

### ✨ Fitur

- Kendali gerak robot melalui perintah suara
- Deteksi dan penghindaran hambatan dengan sensor ultrasonik
- ESP32 sebagai pusat kendali sistem
- Penggerak dua roda dengan motor DC gearbox
- Catu daya baterai, sehingga mobile di area greenhouse

### 🧩 Komponen

| Komponen | Fungsi |
|---|---|
| ESP32 | Mikrokontroler utama |
| Sensor ultrasonik (HC-SR04) | Deteksi hambatan |
| Motor DC gearbox + roda | Penggerak robot |
| Driver motor | Mengatur arah dan kecepatan motor |
| Baterai (holder 2 sel) + regulator tegangan | Catu daya |
| Sasis akrilik + PCB kustom | Rangka dan rangkaian elektronik |

> ⚠️ Sesuaikan tabel ini dengan komponen yang benar-benar dipakai (misalnya tipe driver motor dan modul suara/mikrofon).

### 🖼️ Desain

| Tampak 3D | Tampak Depan | PCB |
|---|---|---|
| ![3D](docs/images/robot-3d-view.png) | ![Depan](docs/images/robot-front-view.png) | ![PCB](docs/images/pcb-3d-view.png) |

### 🚀 Cara Menjalankan

1. Clone repositori ini:
   ```bash
   git clone https://github.com/USERNAME/NAMA-REPO.git
   ```
2. Buka kode program di Arduino IDE / PlatformIO.
3. Pilih board **ESP32**, lalu unggah program ke board.
4. Nyalakan robot dan berikan perintah suara.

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

---

## 🇬🇧 English

This project is the development of a voice-controlled mobile robot designed as an assistant for harvesting activities in a greenhouse environment. The robot uses speech recognition technology as the command interface to control its movement, helping with mobility during harvesting. The system is equipped with an ultrasonic sensor to detect and avoid obstacles, and an ESP32 microcontroller as the central controller. This development aims to deliver a robotics solution that supports the efficiency and ease of agricultural activities through automation technology.

### 🎬 Demo Video

<!-- Replace VIDEO_ID with your YouTube video ID, or drag and drop an .mp4 file into the GitHub README editor -->
[![AI Render Video](https://img.youtube.com/vi/VIDEO_ID/maxresdefault.jpg)](https://www.youtube.com/watch?v=VIDEO_ID)

> 📌 *The AI-rendered video will be added here.*

### ✨ Features

- Robot movement control via voice commands
- Obstacle detection and avoidance using an ultrasonic sensor
- ESP32 as the central system controller
- Two-wheel drive with geared DC motors
- Battery powered, so it can move freely inside the greenhouse

### 🧩 Components

| Component | Function |
|---|---|
| ESP32 | Main microcontroller |
| Ultrasonic sensor (HC-SR04) | Obstacle detection |
| Geared DC motors + wheels | Robot drive |
| Motor driver | Motor direction and speed control |
| Battery (2-cell holder) + voltage regulator | Power supply |
| Acrylic chassis + custom PCB | Frame and electronics |

> ⚠️ Adjust this table to the parts actually used (e.g. motor driver model and voice module/microphone).

### 🖼️ Design

| 3D View | Front View | PCB |
|---|---|---|
| ![3D](docs/images/robot-3d-view.png) | ![Front](docs/images/robot-front-view.png) | ![PCB](docs/images/pcb-3d-view.png) |

### 🚀 Getting Started

1. Clone this repository:
   ```bash
   git clone https://github.com/USERNAME/REPO-NAME.git
   ```
2. Open the source code in Arduino IDE / PlatformIO.
3. Select the **ESP32** board and upload the program.
4. Power on the robot and speak a command.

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
