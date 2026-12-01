
import cv2
import mediapipe as mp


# Section 1 - Exploring MediaPipe

# print(mp.__version__)
# print(dir(mp)) #The dir() function returns a list of names available within the MediaPipe module.
# print(dir(mp.tasks.vision)) # mp -> tasks -> vision and list member names in the Vision API


# Section 2 - Model Configuration

model_path = "models/hand_landmarker.task"

base_options = mp.tasks.BaseOptions(
    model_asset_path=model_path  

# The left side is a keyword parameter name, while the right side is our previously defined variable.
# Its more like 
########################################################################################################
#class BaseOptions:
#
#   def __init__(self, model_asset_path):
#
#       self.model_asset_path = model_asset_path
########################################################################################################
)

# print(type(base_options))
# print(base_options)


# Section 3 - Hand Detector Configuration

options = mp.tasks.vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=mp.tasks.vision.RunningMode.IMAGE,
    num_hands=1
)

# print(type(options))
# print(options)


# Section 4 - Detector Initialisation

detector = mp.tasks.vision.HandLandmarker.create_from_options(options) 

# mp -> tasks -> .... -> create_from_options(...). create_from_options(...) is a predefined class method belonging to the HandLandmarker class.
# unlike from section 3 and 4 here we call a method that creates and returns an object for us. This is know as a factory method

################################################################
#class Car:
#
#   def __init__(self, brand):
#        self.brand = brand
#
#    @classmethod
#    def create_from_options(cls, brand):
#        new_car = cls(brand)
#        return new_car
################################################################
# We have 2 ways to create a Car obeject
#
# 1. car = Car("BMW")
#
# 2. car = Car.create_from_options("BMW")
################################################################

# print(type(detector))
# print("Hand landmark detector initialised successfully")


# Section 5 - Image Preparation

image = cv2.imread("data/images/hand.jpg")

rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

mp_image = mp.Image(
    image_format=mp.ImageFormat.SRGB,
    data=rgb_image
)

# print(type(image))
# print(type(rgb_image))
# print(type(mp_image))


# Section 6 - Hand Landmark Detection

result = detector.detect(mp_image)

# print(type(result))
# print(result)


# Section 7 - Extracting Landmark Coordinates

if result.hand_landmarks:

    landmarks = result.hand_landmarks[0]

    print("Number of detected hands:", len(result.hand_landmarks))
    print("Number of landmarks:", len(landmarks))

    wrist = landmarks[0]

    print("Wrist object type:", type(wrist))

    print("Wrist X:", wrist.x)
    print("Wrist Y:", wrist.y)
    print("Wrist Z:", wrist.z)

else:

    print("No hand detected")


detector.close()
