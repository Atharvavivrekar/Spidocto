import cv2

image1 = cv2.imread("pikachu.png",cv2.IMREAD_COLOR)

#print(image1)
cv2.imshow("Pikachu", image1)
cv2.waitKey(0)

image2 = cv2.imread("pikachu.png",0)
#print(image1)
cv2.imshow("Pikachu", image2)
cv2.imwrite("Pikachubw.png", image2)
cv2.waitKey(0)

b,g,r = cv2.split(image1)
cv2.imwrite("Pikachublue.png", b)
cv2.imshow("Blue saturation", b)

cv2.waitKey(0)
cv2.imwrite("Pikachugreen.png", g)
cv2.imshow("green saturation", g)

cv2.waitKey(0)
cv2.imwrite("Pikachured.png", r)
cv2.imshow("red saturation", r)

cv2.waitKey(0)