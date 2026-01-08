import cv2

image1 = cv2.imread("spiderman.png",cv2.IMREAD_COLOR)
image2 = cv2.imread("octopus.png",cv2.IMREAD_COLOR)
print(image1)

result_image = cv2.addWeighted(image1, 0.5, image2, 0.5, 0.7)
cv2.imshow("result image", result_image)
cv2.imwrite("Spidocto.png", result_image)
cv2.waitKey(0)
subtract = cv2.subtract(image1, image2)
cv2.imshow("result image", subtract)
cv2.imwrite("Spidey.png", subtract)
cv2.waitKey(0)

image3 = cv2.imread("pikachu.png",cv2.IMREAD_COLOR)
rimg =cv2.resize(image3, (300,300))
cv2.imshow("Pikachu", rimg)
cv2.waitKey(0)

