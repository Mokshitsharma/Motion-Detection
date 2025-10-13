import cv2
import numpy as np

# Video file ka sahi path dena zaroori hai (.mp4/.avi)
cap = cv2.VideoCapture(r"C:\Users\dell\Videos\Captures\walking_people.mp4")  # Make sure file exists

# Background subtraction ke liye MOG2
background_subtractor = cv2.createBackgroundSubtractorMOG2()

while True:
    ret, frame = cap.read()

    if not ret:
        break  # Frame nahi mila, video khatam ya galat path

    # Foreground mask bana rahe hain
    fg_mask = background_subtractor.apply(frame)

    # Binary thresholding
    _, thresh = cv2.threshold(fg_mask, 200, 255, cv2.THRESH_BINARY)

    # Contours detect karo
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for contour in contours:
        if cv2.contourArea(contour) < 500:
            continue  # Noise hata rahe hain

        (x, y, w, h) = cv2.boundingRect(contour)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    # Final frame dikhao
    cv2.imshow("Motion Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
