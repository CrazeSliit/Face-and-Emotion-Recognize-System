# Simple Face Recognition and Emotion Detection System

A real-time face recognition and emotion detection system using Python and OpenCV. This system can identify known faces and detect basic emotions from your laptop camera feed using classical computer vision techniques.

## 🎯 Features

- **Real-time Face Detection**: Uses Haar Cascades for fast face detection
- **Face Recognition**: LBPH (Local Binary Pattern Histogram) based recognition
- **Simple Emotion Detection**: Detects emotions like Happy, Neutral, Suspicious based on facial features
- **Persistent Database**: Saves face data locally for future recognition
- **Easy Face Management**: Add, remove, and list registered faces
- **Offline Operation**: Works completely offline - no internet required
- **Lightweight**: Uses only OpenCV and NumPy - no heavy deep learning frameworks

## 🛠️ System Requirements

- **Python**: 3.7 or higher
- **Camera**: Webcam or built-in laptop camera
- **RAM**: Minimum 2GB (4GB recommended)
- **OS**: Windows, macOS, or Linux
- **Storage**: ~50MB for dependencies

## 📦 Installation

### Step 1: Navigate to Project Directory
```bash
cd "c:\Users\ASUS\Desktop\New folder (2)"
```

### Step 2: Install Dependencies
The system only requires two main packages:

```bash
pip install opencv-contrib-python numpy
```

Or using the requirements file:
```bash
pip install -r requirements.txt
```

### Step 3: Test Installation
```bash
python simple_app.py --info
```

## 🚀 Quick Start

### 1. Start the System
```bash
python simple_app.py
```

### 2. Add Your First Face
1. Press 'a' key while the camera is running
2. Enter your name when prompted
3. Position your face in the camera frame (green rectangle should appear)
4. Press SPACE 5 times to capture multiple samples
5. Your face is now registered!

### 3. Start Recognition
The system will now recognize your face and detect emotions in real-time.

## 📋 Usage Guide

### Command Line Options

#### Basic Usage
```bash
# Start the recognition system
python simple_app.py

# Show system information
python simple_app.py --info
```

#### Face Management
```bash
# Add a face from camera
python simple_app.py --mode add_face --name "John Doe"

# Add a face from image file
python simple_app.py --mode add_face --name "Jane Doe" --image "photo.jpg"

# List all registered faces
python simple_app.py --mode list_faces

# Remove a face
python simple_app.py --mode remove_face --name "John Doe"
```

### Keyboard Controls (During Recognition)

| Key | Action |
|-----|--------|
| `q` | Quit the application |
| `a` | Add a new face |
| `s` | Save current frame as screenshot |
| `ESC` | Cancel current operation |
| `SPACE` | Capture face (during face addition) |

### GUI Interface

When running the main application, you'll see:

- **Green boxes**: Around detected faces
- **Face labels**: Show name and confidence score
- **Emotion labels**: Show detected emotion and confidence
- **Instructions**: Displayed at bottom of the screen

## 🗂️ File Structure

```
📁 Face Recognition System/
├── 📄 simple_app.py                # Main application
├── 📄 simple_face_emotion.py       # Core functionality
├── 📄 test_bot.py                  # System testing
├── 📄 requirements.txt             # Dependencies
├── 📄 README.md                    # This file
├── � simple_faces.pkl             # Face database (auto-created)
├── � simple_known_faces/          # Face images (auto-created)
└── 📄 screenshot_*.jpg             # Screenshots (optional)
```

## 🔧 Configuration

### Camera Settings
Edit `simple_face_emotion.py` to modify camera settings:
```python
# Camera resolution
self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# Face detection sensitivity
faces = self.face_cascade.detectMultiScale(gray, 1.3, 5, minSize=(30, 30))
```

### Recognition Sensitivity
Adjust face recognition threshold:
```python
# Lower value = more strict matching
if confidence < 70:  # Threshold for recognition
```

## 🧠 How It Works

### Face Detection
- Uses Haar Cascade Classifiers for real-time face detection
- Detects frontal faces, eyes, and smiles
- Optimized for speed and accuracy

### Face Recognition
- Uses LBPH (Local Binary Pattern Histogram) algorithm
- Trains on multiple samples per person for better accuracy
- Provides confidence scores for recognition

### Emotion Detection
The system uses simple rules based on detected facial features:

| Emotion | Detection Method |
|---------|------------------|
| **Happy** | Smile detected using Haar cascade |
| **Neutral** | Default when 2+ eyes detected |
| **Suspicious** | Only one eye detected |
| **Unknown** | No clear features detected |

## 🔍 Troubleshooting

### Common Issues

#### 1. Camera Not Working
```bash
# Test camera access
python test_bot.py
```
- Ensure no other applications are using the camera
- Try different camera indices (0, 1, 2...)
- Check camera permissions in system settings

#### 2. Poor Face Detection
- Ensure good lighting
- Face the camera directly
- Remove glasses or hats if possible
- Adjust camera angle

#### 3. Poor Recognition Accuracy
- Add more face samples per person (capture 5-10 samples)
- Ensure consistent lighting when adding faces
- Remove faces and re-add with better quality images
- Adjust recognition threshold in code

#### 4. Installation Issues
```bash
# For Windows users with Visual Studio issues
pip install opencv-contrib-python --only-binary=opencv-contrib-python

# Alternative installation
conda install -c conda-forge opencv
```

### Error Messages

| Error | Solution |
|-------|----------|
| "Cannot open camera" | Check camera connection and permissions |
| "No face found" | Ensure face is visible and well-lit |
| "Training failed" | Add more face samples or check data integrity |
| "Import error" | Install missing packages |

## 📊 Performance Tips

1. **Lighting**: Ensure good, even lighting for best results
2. **Distance**: Keep face at 1-3 feet from camera
3. **Angle**: Face the camera directly for best recognition
4. **Multiple Photos**: Add 5+ samples per person for better accuracy
5. **Clean Background**: Avoid cluttered backgrounds when adding faces

## 🔬 Technical Details

### Algorithms Used
- **Face Detection**: Haar Cascade Classifiers
- **Face Recognition**: LBPH (Local Binary Pattern Histogram)
- **Feature Detection**: Eyes and smile detection using Haar cascades

### Performance Characteristics
- **Detection Speed**: ~30 FPS on modern hardware
- **Recognition Accuracy**: 80-95% with good lighting and multiple samples
- **Memory Usage**: ~100MB RAM during operation
- **Storage**: ~1KB per face sample

## 🚀 Advanced Usage

### Batch Face Addition
```python
from simple_face_emotion import SimpleFaceEmotionSystem

system = SimpleFaceEmotionSystem()

# Add multiple faces from a directory
import os
faces_dir = "path/to/faces"
for filename in os.listdir(faces_dir):
    if filename.endswith(('.jpg', '.png')):
        name = filename.split('.')[0]  # Use filename as name
        system.add_known_face(os.path.join(faces_dir, filename), name)
```

### Custom Emotion Detection
```python
def detect_emotion_advanced(self, face_gray, face_roi):
    # Add your custom emotion detection logic here
    # You can integrate with other libraries or models
    return emotion, confidence
```

## 🆚 Comparison with Advanced Systems

| Feature | Simple System | Advanced (DeepFace/dlib) |
|---------|---------------|--------------------------|
| **Setup Complexity** | ⭐⭐ Easy | ⭐⭐⭐⭐⭐ Complex |
| **Dependencies** | Minimal | Heavy |
| **Speed** | ⭐⭐⭐⭐⭐ Fast | ⭐⭐⭐ Moderate |
| **Accuracy** | ⭐⭐⭐ Good | ⭐⭐⭐⭐⭐ Excellent |
| **Emotion Detection** | ⭐⭐ Basic | ⭐⭐⭐⭐⭐ Advanced |
| **Offline Operation** | ✅ Yes | ✅ Yes |
| **Hardware Requirements** | ⭐⭐ Low | ⭐⭐⭐⭐ High |

## 📚 Learning Resources

- [OpenCV Documentation](https://docs.opencv.org/)
- [Haar Cascade Tutorial](https://docs.opencv.org/3.4/db/d28/tutorial_cascade_classifier.html)
- [LBPH Face Recognition](https://docs.opencv.org/4.x/df/d25/tutorial_py_face_recognition.html)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

For issues and questions:
1. Check the troubleshooting section
2. Run the test script: `python test_bot.py`
3. Verify camera functionality
4. Ensure all dependencies are installed

## 🎉 Acknowledgments

- **OpenCV**: Computer vision library
- **NumPy**: Numerical computing library
- **Haar Cascades**: Paul Viola and Michael Jones' face detection algorithm
- **LBPH**: Timo Ahonen et al.'s face recognition algorithm

---

**Happy Face Recognition! 😊📸**

*This system provides a great starting point for learning computer vision and can be extended with more advanced features as needed.*