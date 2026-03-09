import cv2

img = cv2.imread("flower.jpg")

B,G,R = cv2.split(img)

cv2.imshow("Blue saturated", B)
cv2.imshow("Green saturated", G)
cv2.imshow("Red saturated", R)

cv2.waitKey(0)
cv2.destroyAllWindows()