import cv2
import os

image = cv2.imread("pikachu.png",0)
cv2.imshow("Output",image)
path = 'C:/Users/Hiroki/Desktop/Open CV/Lesson 1'
os.chdir(path)
cv2.imwrite("blackandwhite.png",image)
print("Saved successfully")
cv2.waitKey(5000)
cv2.destroyAllWindows()