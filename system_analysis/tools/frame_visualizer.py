"""Visa frames och keypoints"""
import cv2 as cv
# DONE hämta våra valda frame index 
# DONE hämta samma frame från min originalvideo

def show_frame(frame, title="Frame"):
    """Visar en frame i ett fönster. Stängs med tangentryck."""
    cv.imshow(title, frame)
    cv.waitKey(0)
    cv.destroyAllWindows()


def draw_keypoints(frame, keypoints, color=(255,0,0), radius=8):
    """
    Kopiera en frame och rita keypoints på den.
    keypoints är list (x, y) i pixlar, None om en punkt saknas.
    """
    image = frame.copy() # ritar inte på bilden, utan på en kopia

    for point in keypoints:
        if point is None:
            continue # skippa denna loop
        x, y = point # dela upp point i 2 koordinater
        cv.circle(image, (int(x), int(y)), radius, color, -1)

    return image
