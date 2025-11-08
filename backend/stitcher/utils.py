import cv2, numpy as np

def bytes_to_image(file_obj):
    data = np.frombuffer(file_obj.read(), np.uint8)
    img = cv2.imdecode(data, cv2.IMREAD_COLOR)
    file_obj.seek(0)
    return img

def stitch_images_sift(images):
    if len(images) < 2:
        raise ValueError("Need at least 2 images")
    sift = cv2.SIFT_create()

    def stitch_pair(a, b):
        g1, g2 = cv2.cvtColor(a, 6), cv2.cvtColor(b, 6)
        k1, d1 = sift.detectAndCompute(g1, None)
        k2, d2 = sift.detectAndCompute(g2, None)
        matcher = cv2.BFMatcher()
        matches = matcher.knnMatch(d1, d2, k=2)
        good = [m for m, n in matches if m.distance < 0.75*n.distance]
        pts1 = np.float32([k1[m.queryIdx].pt for m in good]).reshape(-1,1,2)
        pts2 = np.float32([k2[m.trainIdx].pt for m in good]).reshape(-1,1,2)
        H, _ = cv2.findHomography(pts2, pts1, cv2.RANSAC)
        w = a.shape[1] + b.shape[1]
        h = max(a.shape[0], b.shape[0])
        result = cv2.warpPerspective(b, H, (w, h))
        result[0:a.shape[0], 0:a.shape[1]] = a
        return result

    pano = images[0]
    for i in range(1, len(images)):
        pano = stitch_pair(pano, images[i])
    return pano
