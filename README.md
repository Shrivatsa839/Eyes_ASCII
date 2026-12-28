# ⚡ ASCII Image — Shatter & Reassemble

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pygame-2.6.1-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/OpenCV-Image%20Processing-red?style=for-the-badge&logo=opencv&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" />
</p>

<p align="center">
  <b>Turning pixels into characters. Turning characters into motion.</b>
  <br/>
  A creative Python experiment that transforms an ordinary image into ASCII art with a cinematic shatter and reassembly animation.
</p>

---

## 🎬 Project Preview

<!-- Add your animation GIF or demo video here -->

<p align="center">
  <img src="assets/demo.gif" width="85%" alt="ASCII Image Shatter and Reassemble Animation"/>
</p>

<p align="center">
  <i>Watch scattered ASCII characters gradually find their way back and reconstruct the original image.</i>
</p>

> 💡 Replace `assets/demo.gif` with your actual demo GIF path when you add it to the repository.

---

## ✨ What Makes It Interesting?

This isn't just another image-to-ASCII converter.

The project takes an image, converts it into hundreds of ASCII characters, and gives those characters an animated life of their own.

**The animation follows three stages:**

| Stage | Description |
|:---:|---|
| 💥 Shatter | ASCII characters begin scattered across the screen. |
| 🧩 Reassemble | Characters gradually move back to their original positions, rebuilding the image one by one. |
| 🖼️ Complete | The reconstructed ASCII image stays on the screen. No automatic second shatter. |

### 🚀 Key Features

- 🖼️ **Image Processing** — Converts input images into grayscale.
- 🔤 **ASCII Conversion** — Maps pixel intensity to different ASCII characters.
- 💥 **Particle Animation** — Treats individual characters as moving particles.
- 🧩 **Gradual Reconstruction** — Reassembles the image character by character.
- 🎯 **One-Time Animation** — Finishes with the complete image displayed permanently.
- 🕹️ **Interactive Controls** — Pause, resume, replay, and exit.
- ⚙️ **Customizable Settings** — Adjust resolution, font size, animation timing, and window dimensions.

---

## 🛠️ Built With

| Technology | Purpose |
|---|---|
| 🐍 Python | Core programming language |
| 🎮 Pygame | Animation and graphical window |
| 👁️ OpenCV | Image processing and resizing |
| 🔢 NumPy | Numerical and pixel operations |

---

## 📁 Project Structure

```text
ASCII-Image-Trend/
│
├── assets/
│   ├── input.jpeg       # Original input image
│   └── demo.gif         # Animation preview
│
├── main.py              # Main application
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation
```

---

## ⚡ Getting Started

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/Shrivatsa839/ASCII-Image-Trend.git
```

### 2. Enter the project directory

```bash
cd ASCII-Image-Trend
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

If you don't have a `requirements.txt` yet, install them directly:

```bash
pip install pygame opencv-python numpy
```

### 6. Add your image

Place your image inside the `assets` folder and name it:

```text
input.jpeg
```

### 7. Run the application

```bash
python main.py
```

And watch your image come together, one character at a time!

---

## 🎮 Controls

| Key | Function |
|:---:|---|
| `SPACE` | Pause / Resume |
| `R` | Replay animation |
| `ESC` | Exit application |

---

## ⚙️ Customization

You can experiment with different settings in `main.py`:

- **Window dimensions** — Change the display size.
- **ASCII width** — Control the number of characters used to represent the image.
- **Font size** — Adjust character visibility and detail.
- **Animation duration** — Control how quickly characters reassemble.
- **Character ramp** — Experiment with different ASCII character combinations.

---

## 🧠 What I Explored

While building this project, I explored:

- Image processing and pixel intensity mapping.
- Converting grayscale images into ASCII representations.
- Particle-based animation using Pygame.
- Position interpolation and movement calculations.
- Real-time rendering and event handling in Python.

---

## 🔮 Future Improvements

- [ ] Multiple ASCII animation styles.
- [ ] Support for different image formats.
- [ ] Customizable particle movement patterns.
- [ ] More animation effects and transitions.
- [ ] Real-time image-to-ASCII conversion.

---

## 👨‍💻 Developer

**Shrivatsa Khandare**

- GitHub: [@Shrivatsa839](https://github.com/Shrivatsa839)

---

<p align="center">
  <b>Built with Python, curiosity, and a little bit of engineering madness. ⚡</b>
  <br/><br/>
  ⭐ If you find this project interesting, consider giving it a star!
</p>
