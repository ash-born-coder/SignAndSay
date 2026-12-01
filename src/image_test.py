import cv2

#------------------------------------------------------------------------
# Section 1
#------------------------------------------------------------------------

# image = cv2.imread("data/images/hand.jpg")

# print(type(image)) #type function returns the datatype or the class of the argument
# print(image.shape) #.shape attribute gives the dimensions of the array
# print(image.size)  #.size attribute gives the total number of numerical elements 
# print(image.ndim)  #.ndim attribute gives the number of dimensions
# print(image.dtype) #.dtype attribute gives the data type of individual elements


# cv2.imshow("Hand Image", image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#-----------------------------------------------------------------------
# Section 2 - Image Resizing
#-----------------------------------------------------------------------

# image = cv2.imread("data/images/hand.jpg")

# resized_image = cv2.resize(image, None, fx=0.5, fy=0.5)

# print(image.shape)
# print(resized_image.shape)

# cv2.imshow("Original Image", image)
# cv2.imshow("Resized Image", resized_image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()

#-----------------------------------------------------------------------
# Section 3 - Colour Conversion
#----------------------------------------------------------------------

image = cv2.imread("data/images/hand.jpg") #Our original image is in BGR format because we loaded it using cv2.imread().

# Convert BGR to RGB because MediaPipe requires RGB input.
rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Check the properties
print(rgb_image.shape)
print(rgb_image.size)
print(rgb_image.dtype)

# Display both representations
cv2.imshow("BGR Image", image)
cv2.imshow("RGB Image", rgb_image)

cv2.imshow("Corrected Image", cv2.cvtColor(rgb_image, cv2.COLOR_RGB2BGR))# Now our rgb_image is in RGB format. However, OpenCV's imshow() expects BGR.


cv2.waitKey(0)
cv2.destroyAllWindows()


