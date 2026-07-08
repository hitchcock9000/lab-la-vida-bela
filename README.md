# Finger Counter — Real-Time Hand Gesture Detection

A real-time computer vision application that detects a hand via webcam and counts how many fingers are raised, displaying the result on screen with live FPS feedback.

---

## Features

- **Real-time hand detection** using Google's MediaPipe Hands model
- **Finger counting** for all five fingers (thumb, index, middle, ring, pinky)
- **Live FPS counter** rendered on the video feed
- **Mirrored camera view** for a natural, selfie-like experience
- **Landmark visualization** — joints and connections drawn directly on the hand

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3 | Core language |
| [OpenCV](https://opencv.org/) | Camera capture & image rendering |
| [MediaPipe](https://mediapipe.dev/) | Hand landmark detection |

---

## Getting Started

### Prerequisites

- Python 3.8+
- A webcam

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/hitchcock9000/lab-la-vida-bela.git
   cd lab-la-vida-bela
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the App

```bash
python fingers_up.py
```

- Hold your hand in front of the webcam.
- The number of raised fingers is printed to the console.
- Press **`q`** to quit.

---

## How It Works

1. Each frame from the webcam is flipped horizontally and converted to RGB.
2. MediaPipe Hands detects up to one hand and returns 21 landmark points.
3. For each finger, the **tip landmark** is compared to a **proximal joint landmark**:
   - If the tip is sufficiently above the joint (by `FINGER_UP_THRESHOLD` pixels), the finger is counted as raised.
   - The thumb uses horizontal (`x`) coordinates to account for its perpendicular range of motion.
4. The count is printed to the console each frame, and tip positions are highlighted with circles on the live feed.

---

## Project Structure

```
lab-la-vida-bela/
├── fingers_up.py       # Main application
├── requirements.txt    # Python dependencies
└── README.md
```

---

## License

This project is open source and available under the [MIT License](LICENSE).