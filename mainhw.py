import cv2

img = cv2.imread(r"C:\Users\Hiroki\Desktop\Open CV\Lesson 1\flower.jpg")

cv2.imshow("Original image", img)

cv2.waitKey(0)
cv2.destroyAllWindows()