import sys, cv2
src, dst = sys.argv[1], sys.argv[2]
im = cv2.imread(src)
im = cv2.fastNlMeansDenoisingColored(im, None, 4, 4, 7, 21)
cv2.imwrite(dst, im, [cv2.IMWRITE_JPEG_QUALITY, 93])
print('ok', dst, im.shape)
