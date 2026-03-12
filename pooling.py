import cv2
import numpy as np

# ----------------------------
# Simple max pooling function
# ----------------------------
def max_pool(img, pool=2):
    h, w = img.shape
    img = img[:h - h % pool, :w - w % pool]

    pooled = img.reshape(
        h // pool, pool,
        w // pool, pool
    ).max(axis=(1, 3))

    return pooled


# ----------------------------
# Load image
# ----------------------------
img = cv2.imread("data/kitty.jpg", cv2.IMREAD_GRAYSCALE)

# ----------------------------
# Convolution (edge detection)
# ----------------------------
edge_kernel = np.array([
    [-1, -1, -1],
    [ 0,  0,  0],
    [ 1,  1,  1]
], dtype=np.float32)

edges = cv2.filter2D(img, -1, edge_kernel)

# ----------------------------
# Max pooling
# ----------------------------
pooled = max_pool(edges, 2)
pooledpooled = max_pool(pooled, 2)

# ----------------------------
# Display results
# ----------------------------
cv2.imshow("Original", img)
cv2.imshow("Edges (Convolution)", edges)
cv2.imshow("Max Pooling Result", pooled)
cv2.imshow("Max Pooling Result (2x)", pooledpooled)

cv2.waitKey(0)
cv2.destroyAllWindows()