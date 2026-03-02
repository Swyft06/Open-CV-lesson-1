import cv2

image = cv2.imread("pikachu.png",1)
cv2.imshow("Original image",image)
B,G,R = cv2.split(image)
cv2.imshow("Blue saturated",B)
cv2.imshow("Green saturated",G)
cv2.imshow("Red saturated",R)

cv2.waitKey(0)
cv2.destroyAllWindows()