import cv2
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
#Opens the default camera (usually the built-in webcam) for video capturing.
# The second parameter, cv2.CAP_DSHOW, specifies the use of DirectShow for video capturing on Windows.

cam.set(3, 650)
cam.set(4, 480)

#Sets the width (3) and height (4) of the camera frame to 650x480 pixels.

detector = cv2.CascadeClassifier(os.path.join(BASE_DIR, 'haarcascade_frontalface_default.xml'))
#Loads the Haar Cascade classifier for face detection from the specified XML file path.

face_id = input("Enter a numeric user ID here: ")
#Prompts the user to enter a numeric user ID, which will be used to label the captured face samples.

print("Taking Samples. Look at the camera..")

#Informs the user that the program is about to start capturing face samples.

count = 0

#Initializes a counter to keep track of the number of face samples taken.

while True:
    ret, img = cam.read()

    #Continuously reads frames from the camera.
    # ret is a boolean indicating if the frame was read correctly, and img is the captured frame.

    converted_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    #Converts the captured frame to grayscale for face detection.

    faces = detector.detectMultiScale(converted_image, 1.3, 5)

    #Detects faces in the grayscale image.
    # The parameters 1.3 and 5 specify the scale factor and the minimum number of neighbors, respectively.

    for (x, y, w, h) in faces:

        #Iterates over the detected faces.
        # Each face is represented by a rectangle with top-left corner (x, y) and width and height (w, h).

        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)

        #Draws a blue rectangle around each detected face on the original image.
        #img: the image on which to draw the rectangle.
        # (x, y): the coordinates of the top-left corner of the rectangle.
        # (x+w, y+h): the coordinates of the bottom-right corner of the rectangle.
        # (255, 0, 0): the color of the rectangle, specified as a tuple of three values representing the intensity of blue, green, and red, respectively.
        #In this case, the color is blue.
        # 2: the thickness of the rectangle's lines, in pixels.

        count += 1

        #Increments the face sample counter.

        cv2.imwrite(os.path.join(BASE_DIR, 'SAMPLES', f"face.{face_id}.{count}.jpg"), converted_image[y:y+h, x:x+w])

        #Saves the detected face region as a grayscale image in the "SAMPLES" directory,
        # using the specified user ID and sample count in the filename.

        cv2.imshow('image', img)

        #Displays the original image with the drawn rectangles in a window named "image".

        k = cv2.waitKey(100) & 0xff

        #Waits for 100 milliseconds for a key press.
        # The result is masked with 0xff to get the lower byte of the key code.

        if k == 27 or count >= 10:
            break

        #If the "Esc" key (ASCII code 27) is pressed or if 10 face samples have been taken, breaks out of the inner loop.

    if count >= 10:
        break

        #If 10 face samples have been taken, breaks out of the outer loop.

print("Samples are taken, closing the program..")
cam.release()
#Releases the camera resource.

cv2.destroyAllWindows()
#Closes all OpenCV windows