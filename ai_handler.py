import cv2
import numpy as np
import face_recognition
from deepface import DeepFace
import os
import pickle
import json
from datetime import datetime
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class FaceRecognitionEmotionSystem:
    def __init__(self):
        self.known_face_encodings = []
        self.known_face_names = []
        self.known_faces_dir = "known_faces"
        self.encodings_file = "face_encodings.pkl"
        
        # Create directory for known faces if it doesn't exist
        if not os.path.exists(self.known_faces_dir):
            os.makedirs(self.known_faces_dir)
        
        # Load existing face encodings
        self.load_known_faces()
        
        # Initialize camera
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            logger.error("Cannot open camera")
            raise ValueError("Cannot access camera")
        
        # Set camera properties for better performance
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)
        
        logger.info("Face Recognition and Emotion Detection System initialized")
    
    def load_known_faces(self):
        """Load known face encodings from file"""
        try:
            if os.path.exists(self.encodings_file):
                with open(self.encodings_file, 'rb') as f:
                    data = pickle.load(f)
                    self.known_face_encodings = data['encodings']
                    self.known_face_names = data['names']
                logger.info(f"Loaded {len(self.known_face_names)} known faces")
            else:
                logger.info("No existing face encodings found")
        except Exception as e:
            logger.error(f"Error loading face encodings: {e}")
    
    def save_known_faces(self):
        """Save known face encodings to file"""
        try:
            data = {
                'encodings': self.known_face_encodings,
                'names': self.known_face_names
            }
            with open(self.encodings_file, 'wb') as f:
                pickle.dump(data, f)
            logger.info("Face encodings saved successfully")
        except Exception as e:
            logger.error(f"Error saving face encodings: {e}")
    
    def add_known_face(self, image_path, person_name):
        """Add a new known face from an image file"""
        try:
            # Load and encode the face
            image = face_recognition.load_image_file(image_path)
            face_encodings = face_recognition.face_encodings(image)
            
            if len(face_encodings) > 0:
                face_encoding = face_encodings[0]
                self.known_face_encodings.append(face_encoding)
                self.known_face_names.append(person_name)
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
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            # Display the frame
            cv2.putText(frame, f"Capturing face for: {person_name}", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(frame, "Press SPACE to capture, ESC to cancel", 
                       (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            cv2.imshow('Capture Face', frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == 32:  # Space key
                # Save the captured frame
                filename = f"{self.known_faces_dir}/{person_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                cv2.imwrite(filename, frame)
                
                # Add to known faces
                success = self.add_known_face(filename, person_name)
                cv2.destroyWindow('Capture Face')
                return success
            elif key == 27:  # Escape key
                cv2.destroyWindow('Capture Face')
                return False
    
    def detect_emotion(self, face_roi):
        """Detect emotion from face region"""
        try:
            # Convert BGR to RGB for DeepFace
            face_rgb = cv2.cvtColor(face_roi, cv2.COLOR_BGR2RGB)
            
            # Analyze emotion
            result = DeepFace.analyze(face_rgb, actions=['emotion'], enforce_detection=False)
            
            if isinstance(result, list):
                result = result[0]
            
            dominant_emotion = result['dominant_emotion']
            emotion_scores = result['emotion']
            
            return dominant_emotion, emotion_scores
        except Exception as e:
            logger.error(f"Error detecting emotion: {e}")
            return "Unknown", {}
    
    def process_frame(self, frame):
        """Process a single frame for face recognition and emotion detection"""
        # Resize frame for faster processing
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb_small_frame = small_frame[:, :, ::-1]
        
        # Find face locations and encodings
        face_locations = face_recognition.face_locations(rgb_small_frame)
        face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)
        
        face_names = []
        face_emotions = []
        
        for face_encoding, face_location in zip(face_encodings, face_locations):
            # Check if face matches any known faces
            matches = face_recognition.compare_faces(self.known_face_encodings, face_encoding)
            name = "Unknown"
            confidence = 0
            
            if True in matches:
                # Find the best match
                face_distances = face_recognition.face_distance(self.known_face_encodings, face_encoding)
                best_match_index = np.argmin(face_distances)
                if matches[best_match_index]:
                    name = self.known_face_names[best_match_index]
                    confidence = 1 - face_distances[best_match_index]
            
            face_names.append(name)
            
            # Extract face ROI for emotion detection
            top, right, bottom, left = face_location
            # Scale back up face locations
            top *= 4
            right *= 4
            bottom *= 4
            left *= 4
            
            # Extract face region
            face_roi = frame[top:bottom, left:right]
            
            if face_roi.size > 0:
                emotion, emotion_scores = self.detect_emotion(face_roi)
                face_emotions.append((emotion, emotion_scores))
            else:
                face_emotions.append(("Unknown", {}))
        
        return face_locations, face_names, face_emotions
    
    def draw_results(self, frame, face_locations, face_names, face_emotions):
        """Draw bounding boxes and labels on the frame"""
        for (top, right, bottom, left), name, (emotion, emotion_scores) in zip(face_locations, face_names, face_emotions):
            # Scale up the face locations
            top *= 4
            right *= 4
            bottom *= 4
            left *= 4
            
            # Draw rectangle around face
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            
            # Draw labels
            label_y = top - 10 if top - 10 > 10 else top + 25
            cv2.putText(frame, f"Name: {name}", (left, label_y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
            
            cv2.putText(frame, f"Emotion: {emotion}", (left, label_y + 25), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
            
            # Show emotion confidence if available
            if emotion_scores:
                emotion_confidence = emotion_scores.get(emotion, 0)
                cv2.putText(frame, f"Confidence: {emotion_confidence:.2f}", 
                           (left, label_y + 50), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        return frame
    
    def start_recognition(self):
        """Start the face recognition and emotion detection system"""
        logger.info("Starting face recognition and emotion detection...")
        logger.info("Press 'q' to quit, 'a' to add new face, 's' to save current frame")
        
        frame_count = 0
        process_every_n_frames = 3  # Process every 3rd frame for better performance
        
        last_face_locations = []
        last_face_names = []
        last_face_emotions = []
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                logger.error("Failed to grab frame")
                break
            
            # Process frame only every nth frame for better performance
            if frame_count % process_every_n_frames == 0:
                face_locations, face_names, face_emotions = self.process_frame(frame)
                last_face_locations = face_locations
                last_face_names = face_names
                last_face_emotions = face_emotions
            
            # Draw results using last processed data
            frame = self.draw_results(frame, last_face_locations, last_face_names, last_face_emotions)
            
            # Add instructions
            cv2.putText(frame, "Press 'q' to quit, 'a' to add face, 's' to save", 
                       (10, frame.shape[0] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Display the frame
            cv2.imshow('Face Recognition & Emotion Detection', frame)
            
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
            
            frame_count += 1
        
        # Cleanup
        self.cap.release()
        cv2.destroyAllWindows()
        logger.info("Face recognition system stopped")
    
    def get_known_faces_info(self):
        """Get information about known faces"""
        return {
            'count': len(self.known_face_names),
            'names': self.known_face_names
        }
    
    def remove_known_face(self, name):
        """Remove a known face by name"""
        try:
            if name in self.known_face_names:
                index = self.known_face_names.index(name)
                self.known_face_names.pop(index)
                self.known_face_encodings.pop(index)
                self.save_known_faces()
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
        system = FaceRecognitionEmotionSystem()
        system.start_recognition()
    except Exception as e:
        logger.error(f"System error: {e}")