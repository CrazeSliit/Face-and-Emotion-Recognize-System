"""
Face Recognition and Emotion Detection System - Main Application
Using simple OpenCV-based face detection and recognition
"""

import sys
import os
import argparse
from simple_face_emotion import SimpleFaceEmotionSystem
import logging

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    """Main function to run the face recognition and emotion detection system"""
    parser = argparse.ArgumentParser(description='Simple Face Recognition and Emotion Detection System')
    parser.add_argument('--mode', choices=['run', 'add_face', 'list_faces', 'remove_face'], 
                       default='run', help='Operation mode')
    parser.add_argument('--name', type=str, help='Name for adding/removing faces')
    parser.add_argument('--image', type=str, help='Image file path for adding face')
    
    args = parser.parse_args()
    
    try:
        # Initialize the system
        system = SimpleFaceEmotionSystem()
        
        if args.mode == 'run':
            # Start the main recognition system
            print("🚀 Starting Simple Face Recognition and Emotion Detection System...")
            print("📋 Instructions:")
            print("   - Press 'q' to quit")
            print("   - Press 'a' to add a new face")
            print("   - Press 's' to save current frame")
            print("   - Make sure your face is well-lit and clearly visible")
            print("\n🎥 Opening camera...")
            
            system.start_recognition()
            
        elif args.mode == 'add_face':
            if not args.name:
                args.name = input("Enter the person's name: ").strip()
            
            if not args.name:
                print("❌ Name is required for adding a face")
                return
            
            if args.image:
                # Add face from image file
                if os.path.exists(args.image):
                    success = system.add_known_face(args.image, args.name)
                    if success:
                        print(f"✅ Successfully added face for {args.name}")
                    else:
                        print(f"❌ Failed to add face for {args.name}")
                else:
                    print(f"❌ Image file not found: {args.image}")
            else:
                # Capture face from camera
                success = system.capture_and_add_face(args.name)
                if success:
                    print(f"✅ Successfully captured and added face for {args.name}")
                else:
                    print(f"❌ Failed to capture face for {args.name}")
        
        elif args.mode == 'list_faces':
            # List all known faces
            info = system.get_known_faces_info()
            print(f"\\n📊 Known Faces Information:")
            print(f"   Total faces: {info['count']}")
            print(f"   Total samples: {info['total_samples']}")
            if info['names']:
                print("   Names:")
                for i, name in enumerate(info['names'], 1):
                    samples = system.known_faces[name]['count']
                    print(f"   {i}. {name} ({samples} samples)")
            else:
                print("   No faces registered yet")
        
        elif args.mode == 'remove_face':
            if not args.name:
                # Show available faces and let user choose
                info = system.get_known_faces_info()
                if info['count'] == 0:
                    print("❌ No faces to remove")
                    return
                
                print("\\n📋 Available faces:")
                for i, name in enumerate(info['names'], 1):
                    samples = system.known_faces[name]['count']
                    print(f"   {i}. {name} ({samples} samples)")
                
                args.name = input("Enter the name to remove: ").strip()
            
            if args.name:
                success = system.remove_known_face(args.name)
                if success:
                    print(f"✅ Successfully removed face: {args.name}")
                else:
                    print(f"❌ Failed to remove face: {args.name}")
            else:
                print("❌ Name is required for removing a face")
    
    except KeyboardInterrupt:
        print("\\n🛑 System interrupted by user")
    except Exception as e:
        logger.error(f"Application error: {e}")
        print(f"❌ Error: {e}")
    finally:
        print("👋 Goodbye!")

def show_system_info():
    """Show system requirements and setup information"""
    print("🔧 Simple Face Recognition and Emotion Detection System")
    print("=" * 60)
    print("📋 System Requirements:")
    print("   - Python 3.7+")
    print("   - Webcam/Camera")
    print("   - Good lighting conditions")
    print("   - Minimum 4GB RAM recommended")
    print("\\n📦 Required packages:")
    print("   - opencv-contrib-python (includes face recognition)")
    print("   - numpy")
    print("\\n🚀 Quick Start:")
    print("   1. Install requirements: pip install opencv-contrib-python numpy")
    print("   2. Run the system: python simple_app.py")
    print("   3. Add faces using 'a' key or: python simple_app.py --mode add_face")
    print("   4. List faces: python simple_app.py --mode list_faces")
    print("\\n🎯 Features:")
    print("   ✅ Real-time face detection using Haar Cascades")
    print("   ✅ Face recognition using LBPH (Local Binary Pattern Histogram)")
    print("   ✅ Simple emotion detection (Happy, Neutral, etc.)")
    print("   ✅ Multiple face samples per person for better accuracy")
    print("   ✅ Persistent face database")
    print("   ✅ Easy face management (add/remove)")
    print("\\n💡 Tips:")
    print("   - Ensure good lighting for better face detection")
    print("   - Keep face centered and at reasonable distance")
    print("   - Add multiple photos per person for better recognition")
    print("   - System works entirely offline - no internet required")
    print("\\n🔍 Emotion Detection:")
    print("   - Happy: Detected based on smile")
    print("   - Neutral: Default emotion")
    print("   - Suspicious: One eye closed")
    print("   - Unknown: No clear features detected")
    print("\\n⚠️  Note: This is a simplified system using basic OpenCV features.")
    print("   For more advanced emotion detection, consider using deep learning models.")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == '--info':
        show_system_info()
    else:
        main()
