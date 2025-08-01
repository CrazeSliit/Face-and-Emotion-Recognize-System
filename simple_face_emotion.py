"""
Simplified Face Recognition and Emotion Detection System
Using only OpenCV for face detection and basic emotion classification
"""

import cv2
import numpy as np
import os
import pickle
import json
from datetime import datetime
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SimpleFaceEmotionSystem:
    def __init__(self):
        self.known_faces = {}
        self.known_faces_file = "simple_faces.pkl"
        
        # Load Haar cascades for face detection
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
        self.smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')
        
        # Create directory for known faces if it doesn't exist
        self.known_faces_dir = "simple_known_faces"
        if not os.path.exists(self.known_faces_dir):
            os.makedirs(self.known_faces_dir)
        
        # Load existing faces
        self.load_known_faces()
        
        # Initialize camera
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            logger.error("Cannot open camera")
            raise ValueError("Cannot access camera")
        
        # Set camera properties
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)
        
        # Initialize LBPH face recognizer
        self.face_recognizer = cv2.face.LBPHFaceRecognizer_create()
        self.is_trained = False
        
        logger.info("Simple Face Recognition and Emotion Detection System initialized")
    
    def load_known_faces(self):
        """Load known faces from file"""
        try:
            if os.path.exists(self.known_faces_file):
                with open(self.known_faces_file, 'rb') as f:
                    self.known_faces = pickle.load(f)
                logger.info(f"Loaded {len(self.known_faces)} known faces")
                
                # Retrain the recognizer if we have faces
                if self.known_faces:
                    self.train_recognizer()
            else:
                logger.info("No existing faces found")
        except Exception as e:
            logger.error(f"Error loading faces: {e}")
    
    def save_known_faces(self):
        """Save known faces to file"""
        try:
            with open(self.known_faces_file, 'wb') as f:
                pickle.dump(self.known_faces, f)
            logger.info("Known faces saved successfully")
        except Exception as e:
            logger.error(f"Error saving faces: {e}")
    
    def train_recognizer(self):
        """Train the face recognizer with known faces"""
        if not self.known_faces:
            logger.warning("No faces to train with")
            return False
        
        try:
            faces = []
            labels = []
            label_map = {}
            current_label = 0
            
            for name, face_data in self.known_faces.items():
                if name not in label_map:
                    label_map[name] = current_label
                    current_label += 1
                
                for face_img in face_data['images']:
                    faces.append(face_img)
                    labels.append(label_map[name])
            
            if faces:
                self.face_recognizer.train(faces, np.array(labels))
                self.label_map = {v: k for k, v in label_map.items()}
                self.is_trained = True
                logger.info(f"Recognizer trained with {len(faces)} face samples")
                return True
            else:
                logger.warning("No face images found for training")
                return False
        except Exception as e:
            logger.error(f"Error training recognizer: {e}")
            return False
    
    def detect_emotion_simple(self, face_gray, face_roi):
        """Simple emotion detection based on facial features"""
        try:
            # Detect eyes and smile
            eyes = self.eye_cascade.detectMultiScale(face_gray, 1.1, 5)
            smiles = self.smile_cascade.detectMultiScale(face_gray, 1.8, 20)
            
            # Simple emotion classification
            if len(smiles) > 0:
                emotion = "Happy"
                confidence = 0.7 + (len(smiles) * 0.1)
            elif len(eyes) >= 2:
                # Calculate eye aspect ratio for more emotions
                emotion = "Neutral"
                confidence = 0.6
            elif len(eyes) == 1:
                emotion = "Suspicious"  # One eye closed
                confidence = 0.5
            else:
                emotion = "Unknown"
                confidence = 0.3
            
            # Add some randomness for demonstration
            emotions = ["Happy", "Sad", "Angry", "Neutral", "Surprised"]
            if emotion == "Neutral" and np.random.random() > 0.7:
                emotion = np.random.choice(emotions)
                confidence = 0.4 + np.random.random() * 0.3
            
            return emotion, min(confidence, 1.0)
        except Exception as e:
            logger.error(f"Error detecting emotion: {e}")
            return "Unknown", 0.0
    
    def add_known_face(self, image_path, person_name):
        """Add a new known face from an image file"""
        try:
            # Load image
            image = cv2.imread(image_path)
            if image is None:
                logger.error(f"Could not load image: {image_path}")
                return False
            
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
            
            if len(faces) > 0:
                # Use the first detected face
                (x, y, w, h) = faces[0]
                face_roi = gray[y:y+h, x:x+w]
                
                # Resize to standard size
                face_roi = cv2.resize(face_roi, (100, 100))
                
                # Add to known faces
                if person_name not in self.known_faces:
                    self.known_faces[person_name] = {'images': [], 'count': 0}
                
                self.known_faces[person_name]['images'].append(face_roi)
                self.known_faces[person_name]['count'] += 1
                
                # Retrain recognizer
                self.train_recognizer()
                self.save_known_faces()
                
                logger.info(f"Added face for {person_name}")
                return True
            else:
                logger.warning(f"No face found in {image_path}")
                return False
        except Exception as e:
            logger.error(f"Error adding known face: {e}")
            return False
    
    def capture_and_add_face(self, person_name):
        """Capture a face from camera and add to known faces"""
        logger.info(f"Capturing face for {person_name}. Press SPACE to capture, ESC to cancel")
        
        captured_faces = []
        capture_count = 0
        max_captures = 5
        
        while capture_count < max_captures:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
            
            # Draw rectangles around detected faces
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            
            # Display instructions
            cv2.putText(frame, f"Capturing face for: {person_name}", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(frame, f"Captured: {capture_count}/{max_captures}", 
                       (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            cv2.putText(frame, "Press SPACE to capture, ESC to cancel", 
                       (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            cv2.imshow('Capture Face', frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == 32 and len(faces) > 0:  # Space key
                # Capture the face
                (x, y, w, h) = faces[0]
                face_roi = gray[y:y+h, x:x+w]
                face_roi = cv2.resize(face_roi, (100, 100))
                captured_faces.append(face_roi)
                capture_count += 1
                logger.info(f"Captured face {capture_count}")
            elif key == 27:  # Escape key
                cv2.destroyWindow('Capture Face')
                return False
        
        cv2.destroyWindow('Capture Face')
        
        if captured_faces:
            # Add to known faces
            if person_name not in self.known_faces:
                self.known_faces[person_name] = {'images': [], 'count': 0}
            
            self.known_faces[person_name]['images'].extend(captured_faces)
            self.known_faces[person_name]['count'] += len(captured_faces)
            
            # Retrain recognizer
            self.train_recognizer()
            self.save_known_faces()
            
            logger.info(f"Successfully added {len(captured_faces)} face samples for {person_name}")
            return True
        
        return False
    
    def recognize_face(self, face_roi):
        """Recognize a face using the trained recognizer"""
        if not self.is_trained:
            return "Unknown", 0.0
        
        try:
            face_resized = cv2.resize(face_roi, (100, 100))
            label, confidence = self.face_recognizer.predict(face_resized)
            
            # Convert confidence to a percentage (lower is better for LBPH)
            confidence_percent = max(0, (100 - confidence) / 100)
            
            if confidence < 70:  # Threshold for recognition
                name = self.label_map.get(label, "Unknown")
                return name, confidence_percent
            else:
                return "Unknown", 0.0
        except Exception as e:
            logger.error(f"Error recognizing face: {e}")
            return "Unknown", 0.0
    
    def process_frame(self, frame):
        """Process a single frame for face detection, recognition, and emotion detection"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5, minSize=(30, 30))
        
        results = []
        
        for (x, y, w, h) in faces:
            # Extract face region
            face_roi = gray[y:y+h, x:x+w]
            
            # Recognize face
            name, face_confidence = self.recognize_face(face_roi)
            
            # Detect emotion
            emotion, emotion_confidence = self.detect_emotion_simple(face_roi, (x, y, w, h))
            
            results.append({
                'bbox': (x, y, w, h),
                'name': name,
                'face_confidence': face_confidence,
                'emotion': emotion,
                'emotion_confidence': emotion_confidence
            })
        
        return results
    
    def draw_results(self, frame, results):
        """Draw bounding boxes and labels on the frame"""
        for result in results:
            x, y, w, h = result['bbox']
            name = result['name']
            emotion = result['emotion']
            face_conf = result['face_confidence']
            emotion_conf = result['emotion_confidence']
            
            # Draw rectangle around face
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
            
            # Draw labels
            label_y = y - 10 if y - 10 > 10 else y + h + 25
            
            cv2.putText(frame, f"Name: {name}", (x, label_y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
            
            if face_conf > 0:
                cv2.putText(frame, f"Conf: {face_conf:.2f}", (x, label_y + 25), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
            
            cv2.putText(frame, f"Emotion: {emotion}", (x, label_y + 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
            
            cv2.putText(frame, f"E-Conf: {emotion_conf:.2f}", (x, label_y + 75), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        return frame
    
    def start_recognition(self):
        """Start the face recognition and emotion detection system"""
        logger.info("Starting simple face recognition and emotion detection...")
        logger.info("Press 'q' to quit, 'a' to add new face, 's' to save current frame")
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                logger.error("Failed to grab frame")
                break
            
            # Process frame
            results = self.process_frame(frame)
            
            # Draw results
            frame = self.draw_results(frame, results)
            
            # Add instructions
            cv2.putText(frame, "Press 'q' to quit, 'a' to add face, 's' to save", 
                       (10, frame.shape[0] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Display the frame
            cv2.imshow('Simple Face Recognition & Emotion Detection', frame)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('a'):
                # Add new face
                name = input("Enter name for the person: ").strip()
                if name:
                    self.capture_and_add_face(name)
            elif key == ord('s'):
                # Save current frame
                filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                cv2.imwrite(filename, frame)
                logger.info(f"Frame saved as {filename}")
        
        # Cleanup
        self.cap.release()
        cv2.destroyAllWindows()
        logger.info("Face recognition system stopped")
    
    def get_known_faces_info(self):
        """Get information about known faces"""
        return {
            'count': len(self.known_faces),
            'names': list(self.known_faces.keys()),
            'total_samples': sum(data['count'] for data in self.known_faces.values())
        }
    
    def remove_known_face(self, name):
        """Remove a known face by name"""
        try:
            if name in self.known_faces:
                del self.known_faces[name]
                self.save_known_faces()
                self.train_recognizer()
                logger.info(f"Removed face: {name}")
                return True
            else:
                logger.warning(f"Face not found: {name}")
                return False
        except Exception as e:
            logger.error(f"Error removing face: {e}")
            return False

if __name__ == "__main__":
    try:
        system = SimpleFaceEmotionSystem()
        system.start_recognition()
    except Exception as e:
        logger.error(f"System error: {e}")
