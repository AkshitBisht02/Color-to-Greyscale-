import cv2 as c;

image=c.imread("image.jpg")
if image is not None:
    i=c.cvtColor(image, c.COLOR_BGR2GRAY) #converts the color image to greyscale
    c.imwrite("greyImage.jpg",i) #writes the greyscale image to a file named "greyImage.jpg"
    c.imshow("greyscale image", i) #displays the greyscale image in a window with the heading "greyscale image"
    c.waitKey(0) #opens the window till any key is pressed
    c.destroyAllWindows() #close all windows
else:
    print("Image not loaded ")


