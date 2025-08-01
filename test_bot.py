"""
Test script for Simple Face Recognition and Emotion Detection System
"""

import cv2
import sys
import os
import numpy as np

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_camera_access():
    """Test if camera is accessible"""
    print("🔍 Testing camera access...")
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ Camera not accessible")
        return False
    
    ret, frame = cap.read()
    cap.release()
    
    if ret and frame is not None:
        print("✅ Camera is working")
        print(f"   Frame shape: {frame.shape}")
        return True
    else:
        print("❌ Camera not working properly")
        return False

def test_opencv_installation():
    """Test OpenCV installation and functionality"""
    print("🔍 Testing OpenCV installation...")
    
    try:
        import cv2
        print(f"✅ OpenCV version: {cv2.__version__}")
        
        # Test basic functionality
        test_image = np.zeros((100, 100, 3), dtype=np.uint8)
        gray = cv2.cvtColor(test_image, cv2.COLOR_BGR2GRAY)
        print("✅ OpenCV basic functions working")
        return True
    except ImportError:
        print("❌ OpenCV not installed")
        return False
    except Exception as e:
        print(f"❌ OpenCV error: {e}")
        return False

def test_opencv_contrib():
    """Test OpenCV contrib modules (face recognition)"""
    print("🔍 Testing OpenCV contrib modules...")
    
    try:
        import cv2
        
        # Test face recognizer
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        print("✅ LBPH Face Recognizer available")
        
        # Test Haar cascades
        face_cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        if os.path.exists(face_cascade_path):
            face_cascade = cv2.CascadeClassifier(face_cascade_path)
            print("✅ Haar Cascade classifiers available")
        else:
            print("❌ Haar Cascade files not found")
            return False
        
        return True
    except AttributeError as e:
        print("❌ OpenCV contrib modules not available")
        print("💡 Install with: pip install opencv-contrib-python")
        return False
    except Exception as e:
        print(f"❌ OpenCV contrib error: {e}")
        return False

def test_numpy_installation():
    """Test NumPy installation"""
    print("🔍 Testing NumPy installation...")
    
    try:
        import numpy as np
        print(f"✅ NumPy version: {np.__version__}")
        
        # Test basic functionality
        arr = np.array([1, 2, 3])
        result = np.mean(arr)
        print("✅ NumPy basic functions working")
        return True
    except ImportError:
        print("❌ NumPy not installed")
        print("💡 Install with: pip install numpy")
        return False
    except Exception as e:
        print(f"❌ NumPy error: {e}")
        return False

def test_face_detection():
    """Test face detection with sample data"""
    print("🔍 Testing face detection functionality...")
    
    try:
        import cv2
        
        # Load face cascade
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        
        # Create a sample test image (white rectangle on black background)
        test_image = np.zeros((200, 200, 3), dtype=np.uint8)
        cv2.rectangle(test_image, (50, 50), (150, 150), (255, 255, 255), -1)
        
        gray = cv2.cvtColor(test_image, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        
        print("✅ Face detection pipeline working")
        print(f"   Test detected {len(faces)} face(s) (expected: 0 for test image)")
        return True
    except Exception as e:
        print(f"❌ Face detection test error: {e}")
        return False

def test_directory_structure():
    """Test if required directories can be created"""
    print("🔍 Testing directory structure...")
    
    try:
        test_dir = "test_simple_faces"
        if not os.path.exists(test_dir):
            os.makedirs(test_dir)
        
        # Test file creation
        test_file = os.path.join(test_dir, "test.txt")
        with open(test_file, 'w') as f:
            f.write("test")
        
        # Cleanup
        os.remove(test_file)
        os.rmdir(test_dir)
        
        print("✅ Directory operations working")
        return True
    except Exception as e:
        print(f"❌ Directory operation error: {e}")
        return False

def test_system_components():
    """Test system components"""
    print("🔍 Testing system components...")
    
    try:
        # Test if we can import our modules
        from simple_face_emotion import SimpleFaceEmotionSystem
        print("✅ Simple face emotion module imported successfully")
        
        # Test basic initialization (mock camera)
        try:
            # This might fail if camera is not available, but that's OK for this test
            system = SimpleFaceEmotionSystem()
            print("✅ System initialization successful")
            system.cap.release()  # Release camera if it was opened
        except ValueError as e:
            if "Cannot access camera" in str(e):
                print("⚠️  Camera not available (this is OK for testing)")
            else:
                raise e
        
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ System component error: {e}")
        return False

def run_interactive_camera_test():
    """Run an interactive camera test with face detection"""
    print("🔍 Running interactive camera test...")
    print("   This will open a camera window with face detection")
    print("   Press 'q' to quit the test")
    
    response = input("   Run interactive test? (y/n): ").lower().strip()
    if response != 'y':
        print("   Skipping interactive test")
        return True
    
    try:
        import cv2
        
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("❌ Cannot open camera")
            return False
        
        # Load face cascade
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        
        frame_count = 0
        while True:
            ret, frame = cap.read()
            if not ret:
                print("❌ Failed to read frame")
                break
            
            frame_count += 1
            
            # Detect faces
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            
            # Draw rectangles around faces
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                cv2.putText(frame, "Face Detected", (x, y-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            # Add test information to frame
            cv2.putText(frame, f"Frame: {frame_count}", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(frame, f"Faces: {len(faces)}", (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(frame, "Press 'q' to quit", (10, 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            cv2.imshow('Camera Test - Face Detection', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
        print("✅ Interactive camera test completed")
        return True
    
    except Exception as e:
        print(f"❌ Interactive test error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Simple Face Recognition System - Component Tests")
    print("=" * 60)
    
    tests = [
        ("Directory Structure", test_directory_structure),
        ("NumPy Installation", test_numpy_installation),
        ("OpenCV Installation", test_opencv_installation),
        ("OpenCV Contrib Modules", test_opencv_contrib),
        ("Face Detection Pipeline", test_face_detection),
        ("Camera Access", test_camera_access),
        ("System Components", test_system_components),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ Test failed with exception: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Test Results Summary:")
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! System is ready to use.")
        print("\n🚀 You can now run:")
        print("   python simple_app.py              # Start the system")
        print("   python simple_app.py --info       # Show system info")
        print("   python simple_app.py --mode list_faces  # List registered faces")
        
        # Offer to run interactive test
        run_interactive_camera_test()
    else:
        print("⚠️  Some tests failed. Please check the installation.")
        print("\n💡 Quick fixes:")
        
        failed_tests = [name for name, result in results if not result]
        
        if "OpenCV Installation" in failed_tests:
            print("   pip install opencv-python")
        if "OpenCV Contrib Modules" in failed_tests:
            print("   pip install opencv-contrib-python")
        if "NumPy Installation" in failed_tests:
            print("   pip install numpy")
        if "Camera Access" in failed_tests:
            print("   - Check camera permissions")
            print("   - Close other applications using the camera")
            print("   - Try a different camera index")
        
        print("\n🔧 Full installation command:")
        print("   pip install opencv-contrib-python numpy")

if __name__ == "__main__":
    main()