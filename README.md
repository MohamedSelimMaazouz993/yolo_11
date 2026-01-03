# YOLO11 — Real-time Detection Demo ✅

A minimal demo that uses a local YOLO model (`yolo11n.pt`) to run real-time object detection from your webcam using OpenCV and the Ultralytics package.

---

## 🔧 Prerequisites

- **Python 3.8+**
- A working webcam (or a video file for testing)
- Files present in this repository:
  - `test.py` — demo script
  - `yolo11n.pt` — model weights
  - `requirements.txt` — base deps (may not contain every package required below)

> Tip: On Windows, use PowerShell or cmd for the commands below.

---

## 📦 Installation

1. (Optional) Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

2. Install base requirements:

```bash
pip install -r requirements.txt
```

3. Install packages required by the demo (if not already installed):

```bash
pip install opencv-python ultralytics
```

Note: `ultralytics` manages PyTorch requirements; if you need GPU support, ensure you have a CUDA-enabled PyTorch build installed.

---

## ▶️ Usage

Run the demo (uses default webcam index 0):

```bash
python test.py
```

- The window `YOLO11 Real-time Detection` will show annotated frames.
- Press `q` to quit the demo.

If you want to use a different camera or a video file, edit `test.py` and change the `cv2.VideoCapture(0)` argument to a file path or different index.

---

## ⚠️ Troubleshooting

- "ModuleNotFoundError: No module named 'ultralytics'" → `pip install ultralytics`
- Webcam doesn't open / black frames → check camera permission, try other indices like `1`, `2`, etc., or test with a video file.
- High CPU usage / performance issues → consider running on a machine with a compatible GPU and install a CUDA-enabled PyTorch build.

---

## 📝 Notes

- This repo provides the `yolo11n.pt` model file. If you replace it, ensure the filename in `test.py` matches the model path.
- Input from the webcam is not recorded or sent anywhere by this script, but be mindful of privacy when running on shared devices.

---

## Contributing & License

Contributions are welcome — open an issue or a pull request. Check for a `LICENSE` file for licensing details (none included by default).

---

If you'd like, I can also:

- Add a `requirements-dev.txt` or update `requirements.txt` to include `opencv-python` and `ultralytics`.
- Create a short usage GIF or a sample video and a script to test on files.

If you want any of those, tell me which one to add next. ✨
