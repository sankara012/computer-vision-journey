import cv2
import numpy as np

np.random.seed(0)
size = 100
sq = np.zeros((size, size), dtype=np.float32)
sq[30:70, 30:70] = 200
noisy = np.clip(sq + np.random.normal(0, 30, (size, size)), 0, 255).astype(np.uint8)

def noise(img):
    # how noisy is a flat patch inside the square? (lower = cleaner)
    return img[40:60, 40:60].std()

def edge_width(img):
    # how many pixels does the square's left edge take to go from dark to bright?
    profile = img[40:60, 10:50].astype(float).mean(axis=0)
    lo, hi = profile[:5].mean(), profile[-5:].mean()
    return int(((profile > lo + 0.1 * (hi - lo)) & (profile < lo + 0.9 * (hi - lo))).sum())

sizes = [3, 5, 9, 15]
box   = [cv2.blur(noisy, (k, k)) for k in sizes]
gauss = [cv2.GaussianBlur(noisy, (k, k), 0) for k in sizes]

print("original: noise %.1f | edge width %d" % (noise(noisy), edge_width(noisy)))
for k, b, g in zip(sizes, box, gauss):
    print("k=%2d | box: noise %.1f edge %d | gaussian: noise %.1f edge %d" %
          (k, noise(b), edge_width(b), noise(g), edge_width(g)))

row1 = np.hstack([noisy] + box)
row2 = np.hstack([noisy] + gauss)
cv2.imshow("top: box 3 5 9 15 | bottom: gaussian 3 5 9 15",
           cv2.resize(np.vstack([row1, row2]), None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST))
cv2.waitKey(0)
cv2.destroyAllWindows()