import cv2
import numpy as np
import os
from PIL import Image
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(BASE_DIR, 'SAMPLES')

try:
    recognizer = cv2.face.LBPHFaceRecognizer_create()

    #Attempts to create a Local Binary Patterns Histograms (LBPH) face recognizer.


except AttributeError:
    # If face module is not found, ensure opencv-contrib-python is installed
    raise ImportError("The 'cv2.face' module is not available. Ensure you have 'opencv-contrib-python' installed.")

detector = cv2.CascadeClassifier(os.path.join(BASE_DIR, 'haarcascade_frontalface_default.xml'))
#Loads the Haar Cascade classifier for face detection from the specified XML file path.
def Images_And_Labels(path):
    #This function takes a directory path as input and returns face samples and their corresponding IDs.

    imagePaths = [os.path.join(path, f) for f in os.listdir(path)]
    #A list of file paths for all images in the specified directory.

    faceSamples = [] #An empty list to store face samples.
    ids = [] # An empty list to store corresponding IDs for each face sample.

    for imagePath in imagePaths: # Loops through each image path.

        img = cv2.imread(imagePath, cv2.IMREAD_GRAYSCALE)  # Read the image directly with OpenCV

        #Reads the image in grayscale mode.

        id = int(os.path.split(imagePath)[-1].split(".")[1])

        # Extracts the user ID from the filename.
        # The filename is expected to be in the format face.user_id.image_number.jpg.
        # The split and indexing operations extract the user ID.

        faces = detector.detectMultiScale(img)

        #Detects faces in the image.

        for (x, y, w, h) in faces: # Loops through each detected face
            faceSamples.append(img[y:y+h, x:x+w])

            #Crops the face region and appends it to faceSamples

            ids.append(id)

            #Appends the corresponding user ID to ids.

    return faceSamples, ids
#Returns the lists of face samples and IDs.

print("Training faces. It will take a few seconds. Please wait...")

faces, ids = Images_And_Labels(path)

#Calls the Images_And_Labels function to get the face samples and IDs.

recognizer.train(faces, np.array(ids))

#Trains the recognizer using the face samples and their corresponding IDs.

trainer_dir = os.path.join(BASE_DIR, 'TRAINER')
if not os.path.exists(trainer_dir):
    # Checks if the "TRAINER" directory exists.
    os.makedirs(trainer_dir)
    #If the directory does not exist, it creates it.

recognizer.save(os.path.join(trainer_dir, 'trainer.yml'))

#Saves the trained model to a file named trainer.yml in the "TRAINER" directory.

print("Model trained. Now we can recognize your face.")