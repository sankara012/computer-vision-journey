##DAY46:  Custom Kernels: Sharpening and Edges
#Challenge:  apply identity, sharpen and a horizontal-edge kernel


import cv2
import numpy as np

img = cv2.imread("razak.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

identity = np.array([[0, 0, 0],
                     [0, 1, 0],
                     [0, 0, 0]], dtype=np.float32)
sharpen = np.array([[ 0, -1,  0],
                    [-1,  5, -1],
                    [ 0, -1,  0]], dtype=np.float32)
left_right = np.array([[-1, 0, 1],
                       [-2, 0, 2],
                       [-1, 0, 1]], dtype=np.float32)              # Day 43's kernel
top_bottom =np.array([[-1, -2, -1],
 [0, 0, 0],
 [1,2, 1]],  dtype=np.float32)

same   = cv2.filter2D(gray, -1, identity)
sharp  = cv2.filter2D(gray, -1, sharpen)
edge8  = cv2.filter2D(gray, -1, top_bottom)                        # stays uint8
edge32 = cv2.filter2D(gray,cv2.CV_32F, top_bottom)                 # keep negative values with cv2.CV_32F
edge_abs = cv2.convertScaleAbs(edge32)

print("identity changes nothing:", np.array_equal(same, gray))
print("sums: sharpen %.0f | top_bottom %.0f" % (sharpen.sum(), top_bottom.sum()))
print("edge pixels (non-zero): uint8 %.1f%% | float then abs %.1f%%" %
      (100 * (edge8 > 0).mean(), 100 * (edge_abs > 0).mean()))

row = np.hstack([gray, sharp, edge8, edge_abs])
cv2.imshow("gray | sharpen | edge uint8 | edge abs", cv2.resize(row, None, fx=0.4, fy=0.4))
cv2.waitKey(0)
cv2.destroyAllWindows()