##DAY41:Kernels and filter2D
##Cahllenge: apply My Day 13 manual_blur and filter2D to the same noisy image and compare the results and run times

"""
A kernel is a small matrix slid over the image; each output pixel is a weighted sum of its
neighborhood
"""

import cv2
import numpy as np
import time

np.random.seed(0)
size = 100
sq = np.zeros((size, size), dtype=np.float32)
sq[30:70, 30:70] = 200
noisy = np.clip(sq + np.random.normal(0, 30, (size, size)), 0, 255).astype(np.uint8)

# --- My Day 13 manual_blur(image, k) function ---
def manual_blur(image, k=1):
  output = np.zeros_like(image, dtype=np.float32)
  h, w = image.shape
  for i in range(h):
    for j in range(w):
      i_min, i_max = max(0, i-k), min(h, i+k+1)
      j_min, j_max = max(0, j-k), min(w, j+k+1)

      neighborhood = image[i_min:i_max, j_min:j_max]
      output[i, j] = neighborhood.mean()
  return output.astype(np.uint8)

kernel = np.ones((5, 5), np.float32) /25

t0 = time.perf_counter()
mine = manual_blur(noisy, k=2)
t_mine = time.perf_counter() - t0

t0 = time.perf_counter()
fast = cv2.filter2D(noisy, -1, kernel)
t_fast = time.perf_counter() - t0

diff = np.abs(mine.astype(int) - fast.astype(int))
interior = diff[2:-2, 2:-2]
border = np.ones_like(diff, dtype=bool)
border[2:-2, 2:-2] = False

print("max difference, interior:", interior.max())
print("max difference, border:  ", diff[border].max())
print("manual: %.4f s | filter2D: %.6f s" % (t_mine, t_fast))

cv2.imshow("noisy | manual | filter2D",
           cv2.resize(np.hstack([noisy, mine, fast]), None, fx=3, fy=3, interpolation=cv2.INTER_NEAREST))
cv2.waitKey(0)
cv2.destroyAllWindows()