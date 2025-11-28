# Gesture Volume Control 🎵🖐️

Control your system volume using hand gestures detected via your webcam. This project uses **MediaPipe** for hand tracking and **OpenCV** for video processing.

![Python](https://img.shields.io/badge/Python-3.7%2B-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hands-orange)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

## 📋 Features

- **Real-time hand tracking** using MediaPipe's hand detection model
- **Volume control** by pinching gesture (thumb and index finger distance)
- **Visual feedback** with hand skeleton overlay and volume percentage display
- **Smooth volume transitions** to avoid sudden jumps
- **FPS display** for performance monitoring

## 🔧 Requirements

- Python 3.7 or higher
- Windows OS (for pycaw audio control)
- Webcam

### Dependencies

```
opencv-python
mediapipe
numpy
pycaw
comtypes
```

## 💾 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Idhant-Mehta/volume-guesture-contol-.git
   cd volume-guesture-contol-
   ```

2. **Install required packages:**
   ```bash
   pip install opencv-python mediapipe numpy pycaw comtypes
   ```

## 🚀 Usage

Run the script:

```bash
python HandTrackingModule.py
```

### Controls

| Action | Result |
|--------|--------|
| **Pinch fingers together** (thumb + index) | Decrease volume (0%) |
| **Spread fingers apart** (thumb + index) | Increase volume (100%) |
| **Press ESC** | Exit the application |

## 📸 Output

### How It Works

The application detects your hand and tracks the distance between your **thumb tip** and **index finger tip**:

```
         ✋ Hand Detection
         
    🔴 Index Tip (Landmark 8)
         \
          \  Distance = Volume
           \
            🔴 Thumb Tip (Landmark 4)

Closer = Lower Volume 🔈
Further = Higher Volume 🔊
```

### Visual Output Example

When running the application, you will see:

```
┌─────────────────────────────────────────┐
│  FPS: 30                                │
│  Vol: 65 %                              │
│                                         │
│           ╱╲                            │
│          ╱  ╲                           │
│    🟣───────────🟣  (thumb to index)    │
│         🟢                              │
│        (midpoint)                       │
│                                         │
│    [Hand skeleton overlay visible]      │
│                                         │
└─────────────────────────────────────────┘
```

### Output Display Elements

| Element | Description | Color |
|---------|-------------|-------|
| **FPS Counter** | Frames per second | 🔵 Blue |
| **Volume %** | Current volume level | 🟢 Green |
| **Finger Points** | Thumb and index tips | 🟣 Magenta |
| **Connection Line** | Line between fingers | 🟣 Magenta |
| **Center Point** | Midpoint of finger distance | 🟢 Green |
| **Hand Skeleton** | MediaPipe hand landmarks | Default |

## 🔍 How It Works

1. **Capture Video:** The webcam captures video frames in real-time
2. **Hand Detection:** MediaPipe detects hand landmarks in each frame
3. **Calculate Distance:** Measures pixel distance between thumb tip (landmark 4) and index tip (landmark 8)
4. **Map to Volume:** Distance is mapped to volume percentage (0-100%)
5. **Apply Smoothing:** Volume changes are smoothed to prevent sudden jumps
6. **Set System Volume:** The calculated volume is applied to Windows audio

### Distance to Volume Mapping

```
Distance (pixels)    Volume
─────────────────    ──────
     20 px      →      0%
     110 px     →     50%
     200 px     →    100%
```

## ⚙️ Configuration

You can adjust these parameters in the code:

```python
MIN_DIST = 20    # pixels -> corresponds to 0% volume
MAX_DIST = 200   # pixels -> corresponds to 100% volume
smoothness = 5   # higher = smoother but slower response
```

## 📁 File Structure

```
volume-guesture-contol-/
├── HandTrackingModule.py    # Main application script
└── README.md                # This file
```

## 🤝 Contributing

Feel free to fork this repository and submit pull requests for improvements!

## 📄 License

This project is open source and available for educational purposes.

## ⚠️ Notes

- This application is designed for **Windows** due to the `pycaw` library for audio control
- Ensure adequate lighting for better hand detection
- Adjust `MIN_DIST` and `MAX_DIST` based on your camera setup and hand distance

---

Made with ❤️ using Python, OpenCV, and MediaPipe
