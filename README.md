![Python](https://img.shields.io/badge/Python-3.10-blue)

![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)

![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand%20Tracking-orange)

# 🖐️ AI Gesture Quiz

An interactive quiz application that uses Computer Vision and Hand Gesture Recognition to answer multiple-choice questions without touching the keyboard or mouse.

This project was developed using Python, OpenCV, MediaPipe, and Pygame.

---

## 📸 Preview

> Tambahkan screenshot atau GIF demo di sini.

![Preview](screenshots/gameplay.gif)

---

## ✨ Features

- 🖐️ Real-time hand tracking
- 🤖 AI-based finger recognition
- 🎯 Multiple choice quiz
- ⏳ Countdown timer
- 🎵 Sound effects
- 🎨 Modern game-style interface
- 🔄 Replay without restarting the application
- ⭕ Hold Gesture Detection (anti-flicker)

---

## 🛠️ Tech Stack

- Python
- OpenCV
- MediaPipe
- Pygame

---

## 📁 Project Structure

```text
gesture-quiz-ai/
│
├── assets/
│   ├── correct.mp3
│   ├── wrong.mp3
│   └── bg.mp3
│
├── screenshots/
│   └── gameplay.png
│
├── main.py
├── hand_tracker.py
├── gesture.py
├── quiz.py
├── ui.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

Clone repository

```bash
git clone https://github.com/azmilramadhan/gesture-quiz-ai.git
```

Masuk ke folder project

```bash
cd gesture-quiz-ai
```

Install dependencies

```bash
pip install -r requirements.txt
```

Jalankan program

```bash
python main.py
```

---

## 🎮 Controls

| Gesture | Function |
|---------|----------|
| ☝️ 1 Finger | Select A |
| ✌️ 2 Fingers | Select B |
| 🤟 3 Fingers | Select C |
| 🖖 4 Fingers | Select D |
| ✋ 5 Fingers | Submit Answer |

---

## 💡 How It Works

1. Camera detects the user's hand.
2. MediaPipe extracts hand landmarks.
3. Finger counting identifies the selected option.
4. Hold Gesture Detection prevents accidental input.
5. The answer is checked and feedback is displayed.

---

## 🚀 Future Improvements

- Voice feedback
- More quiz categories
- Difficulty levels
- Leaderboard
- Better UI animation
- Question database
- Multiplayer mode

---

## 👨‍💻 Author

Azmil Ramadhan

Mechatronics & Artificial Intelligence Student

Universitas Pendidikan Indonesia

LinkedIn:
www.linkedin.com/in/azmilbuilds
