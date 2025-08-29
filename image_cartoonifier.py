import cv2
import matplotlib.pyplot as plt

 
img = cv2.imread("my_photo.jpg")   
img = cv2.resize(img, (600, 600))   
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

 
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

 
gray_blur = cv2.medianBlur(gray, 5)

 
edges = cv2.adaptiveThreshold(gray_blur, 255,
                              cv2.ADAPTIVE_THRESH_MEAN_C,
                              cv2.THRESH_BINARY,
                              blockSize=9,
                              C=9)

 
color = cv2.bilateralFilter(img, d=9, sigmaColor=300, sigmaSpace=300)

 
cartoon = cv2.bitwise_and(color, color, mask=edges)

 
titles = ["Original Image", "Cartoon Image"]
images = [img_rgb, cv2.cvtColor(cartoon, cv2.COLOR_BGR2RGB)]

for i in range(2):
    plt.subplot(1, 2, i + 1)
    plt.imshow(images[i])
    plt.title(titles[i])
    plt.axis("off")

plt.tight_layout()
plt.show()