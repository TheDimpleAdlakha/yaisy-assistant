import cv2
import time

def run_face_recognition(timeout=2):
    import os
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    
    # Initialize the recognizer and load the trained model
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read(os.path.join(BASE_DIR, 'TRAINER', 'trainer.yml'))

    # Path to the Haar Cascade file
    cascade_path = os.path.join(BASE_DIR, 'haarcascade_frontalface_default.xml')
    face_cascade = cv2.CascadeClassifier(cascade_path)

    # Font for text on the output window
    font = cv2.FONT_HERSHEY_SIMPLEX

    # User ID and names list (Expanded to support all your trained IDs 1-10)
    id = 2
    names = ['', 'dimple', 'dimple', 'dimple', 'dimple', 'dimple', 'dimple', 'dimple', 'dimple', 'dimple', 'dimple']

    # Initialize and set up the webcam
    cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    cam.set(3, 640)  # Set the width
    cam.set(4, 480)  # Set the height

    # Minimum window size to be recognized as a face
    minW = 0.1 * cam.get(3)
    minH = 0.1 * cam.get(4)

    start_time = time.time()
    recognized = False

    while time.time() - start_time < timeout:
        ret, img = cam.read()
        converted_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(
            converted_image,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(int(minW), int(minH)),
        )

        for (x, y, w, h) in faces:
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
            predicted_id, accuracy = recognizer.predict(converted_image[y:y + h, x:x + w])

            if accuracy < 100:
                if predicted_id < len(names):
                    id = names[predicted_id]
                else:
                    id = "unknown"
                accuracy = " {0}%".format(round(100 - accuracy))
                if id == 'dimple':  # Replace 'Yash' with the actual name for matching
                    recognized = True
                    break
            else:
                id = "unknown"
                accuracy = " {0}%".format(round(100 - accuracy))

            cv2.putText(img, str(id), (x + 5, y - 5), font, 1, (255, 255, 255), 2)
            cv2.putText(img, str(accuracy), (x + 5, y + h - 5), font, 1, (255, 255, 0), 1)

        cv2.imshow('camera', img)
        if recognized:
            break

        k = cv2.waitKey(10) & 0xff  # Press 'ESC' for exiting video
        if k == 27:
            break

    # Clean up
    cam.release()
    cv2.destroyAllWindows()
    return recognized

# run_face_recognition()