##DAY45: Median and Bilateral Filters
#Challenge:  add salt-and-pepper noise (random pixels set to 0 and 255) to the dolphin and compare Gaussian, median and bilateral results.

import cv2
import numpy as np

dol = cv2.imread("img.png")
h, w = dol.shape[:2]

np.random.seed(1)
r = np.random.rand(h, w)
noisy = dol.copy()
noisy[r < 0.025] = 0
noisy[r > 0.975] = 255

gauss = cv2.GaussianBlur(noisy, (5, 5), 0)
median = cv2.medianBlur(noisy, 5)
bilateral = cv2.bilateralFilter(noisy, 9, 75, 75)

def mae(o):
    return np.abs(o.astype(int) - dol.astype(int)).mean()    # average error against the clean picture

for name, o in [("noisy", noisy), ("gaussian", gauss), ("median", median), ("bilateral", bilateral)]:
    print("%-10s mean error: %.2f" % (name, mae(o)))

row = np.hstack([noisy, gauss, median, bilateral])
cv2.imshow("noisy | gaussian | median | bilateral", cv2.resize(row, None, fx=0.4, fy=0.4))
cv2.waitKey(0)
cv2.destroyAllWindows()