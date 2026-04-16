import cv2

pikaimage = cv2.imread("images-opencv\pika.png")
cv2.imshow("Pikaimage",pikaimage)
cv2.waitKey(0)

#gaussian blur
gaussianblurimage = cv2.GaussianBlur(pikaimage,(7,7),0,borderType=cv2.BORDER_REFLECT) #reflect,replicate,wrap,etc.
cv2.imshow("gaussianblurimage",gaussianblurimage)
cv2.waitKey(0)

#median blur
medianblurimage = cv2.medianBlur(pikaimage,5)
cv2.imshow("medianblurimage",medianblurimage)
cv2.waitKey(0)

#bilatera blur
bilaterablurimage = cv2.bilateralFilter(pikaimage,50,70,75)
cv2.imshow("bilaterablurimage",bilaterablurimage)
cv2.waitKey(0)

#borders
#borderimage = cv2.copyMakeBorder(pikaimage,top=25,bottom=15,left=20,right=10,borderType=cv2.BORDER_REFLECT,value=(155,200,25))
borderimage = cv2.copyMakeBorder(pikaimage,top=25,bottom=15,left=20,right=10,borderType=cv2.BORDER_CONSTANT,value=(155,200,25))
cv2.imshow("borderimage",borderimage)
cv2.waitKey(0)

cv2.destroyAllWindows()