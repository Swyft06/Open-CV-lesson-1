import cv2

image = cv2.imread("pikachu.png",0)
cv2.imshow("Output window",image)
cv2.waitKey(0)
cv2.destroyAllWindows()