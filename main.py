import os
import cv2
import time
import numpy as np
import mediapipe as mp

# Reduce TensorFlow Lite logs
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode


class HandDetector:
    def __init__(self, max_hands=2):

        options = HandLandmarkerOptions(
            base_options=BaseOptions(
                model_asset_path="hand_landmarker.task"
            ),
            running_mode=VisionRunningMode.VIDEO,
            num_hands=max_hands,
        )

        self.landmarker = HandLandmarker.create_from_options(options)
        self.results = None
        self.last_timestamp = 0

        # Cache landmark connections once, no need to fetch them again every frame
        self.connections = mp.tasks.vision.HandLandmarksConnections.HAND_CONNECTIONS

    def detect(self, frame):

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        timestamp = int(time.time() * 1000)

        if timestamp <= self.last_timestamp:
            timestamp = self.last_timestamp + 1

        self.last_timestamp = timestamp

        self.results = self.landmarker.detect_for_video(
            mp_image,
            timestamp
        )

        return self.results

    def draw(self, frame):

        if not self.results:
            return frame

        h, w, _ = frame.shape

        for hand in self.results.hand_landmarks:

            # Draw connections
            for connection in self.connections:

                start = hand[connection.start]
                end = hand[connection.end]

                x1, y1 = int(start.x * w), int(start.y * h)
                x2, y2 = int(end.x * w), int(end.y * h)

                cv2.line(frame, (x1, y1), (x2, y2), (255, 255, 255), 2)

            # Draw landmarks
            for point in hand:

                x = int(point.x * w)
                y = int(point.y * h)

                cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)

        return frame

    def close(self):
        self.landmarker.close()


def draw_ui(frame, colors, current_color):
    h, w = frame.shape[:2]
    
    # Calculate palette dimensions
    box_w = 40 + len(colors) * 55
    box_x = w - box_w - 20
    
    # Draw dark background box (top right)
    cv2.rectangle(frame, (box_x, 20), (w - 20, 80), (30, 30, 30), cv2.FILLED)
    
    # Draw color circles
    for i, color in enumerate(colors):
        cx = box_x + 60 + (i * 55)
        cy = 50
        cv2.circle(frame, (cx, cy), 20, color, cv2.FILLED)
        
        # Highlight if selected
        if color == current_color:
            cv2.circle(frame, (cx, cy), 24, (255, 255, 255), 3)

    # Draw Reset Button (top left)
    cv2.rectangle(frame, (20, 20), (120, 70), (40, 40, 150), cv2.FILLED)
    cv2.putText(frame, "RESET", (35, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)


def check_fingers_up(hand_landmarks):
    # Tip IDs for Index, Middle, Ring, Pinky
    tip_ids = [8, 12, 16, 20]
    # PIP (Joint) IDs for Index, Middle, Ring, Pinky
    pip_ids = [6, 10, 14, 18]
    
    fingers = []
    for tip, pip in zip(tip_ids, pip_ids):
        # In MediaPipe, y decreases as we go up. So tip.y < pip.y means finger is UP.
        if hand_landmarks[tip].y < hand_landmarks[pip].y:
            fingers.append(1)
        else:
            fingers.append(0)
    return fingers


def fit_to_window(frame, win_w, win_h):
    """
    Scale the frame to fit inside the window size (win_w x win_h)
    without changing its aspect ratio (no stretching). The remaining
    space is filled with black (letterbox) instead of stretching/squeezing
    the image.
    """

    h, w = frame.shape[:2]

    if win_w <= 0 or win_h <= 0:
        return frame

    scale = min(win_w / w, win_h / h)
    new_w, new_h = max(1, int(w * scale)), max(1, int(h * scale))

    resized = cv2.resize(frame, (new_w, new_h), interpolation=cv2.INTER_AREA)

    canvas = np.zeros((win_h, win_w, 3), dtype=np.uint8)

    x_off = (win_w - new_w) // 2
    y_off = (win_h - new_h) // 2

    canvas[y_off:y_off + new_h, x_off:x_off + new_w] = resized

    return canvas


def main():

    cap = cv2.VideoCapture(0)

    # Force the camera to use a high resolution (HD/Full HD)
    # This often widens the camera's field of view (FOV) so it doesn't feel "zoomed in"
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    detector = HandDetector()

    cv2.namedWindow("Hand Tracking", cv2.WINDOW_NORMAL)

    # State Variables
    colors = [
        (255, 255, 255), # White
        (0, 0, 255),     # Red (BGR format)
        (0, 255, 0),     # Green
        (255, 0, 0),     # Blue
        (0, 255, 255),   # Yellow
        (203, 192, 255), # Pink
        (255, 0, 255)    # Purple
    ]
    draw_color = colors[0]
    brush_thickness = 10
    eraser_thickness = 50
    xp, yp = 0, 0
    canvas_img = None

    while True:

        success, frame = cap.read()

        if not success:
            break

        frame = cv2.flip(frame, 1)

        detector.detect(frame)
        frame = detector.draw(frame)

        if canvas_img is None:
            canvas_img = np.zeros_like(frame)

        # Draw UI on frame
        draw_ui(frame, colors, draw_color)

        if detector.results and detector.results.hand_landmarks:
            hand = detector.results.hand_landmarks[0]
            fingers = check_fingers_up(hand)
            
            h, w = frame.shape[:2]
            x1, y1 = int(hand[8].x * w), int(hand[8].y * h)
            x2, y2 = int(hand[12].x * w), int(hand[12].y * h)
            
            # Check Reset Button (index finger is inside the top-left box)
            if fingers[0] == 1 and 20 <= x1 <= 120 and 20 <= y1 <= 70:
                canvas_img = np.zeros_like(frame)
                cv2.putText(frame, "CANVAS RESET", (140, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                xp, yp = 0, 0
                
            # Eraser Mode (Index, Middle, Pinky)
            elif fingers == [1, 1, 0, 1]:
                cv2.circle(frame, (x1, y1), eraser_thickness//2, (255, 255, 255), 2)
                if xp == 0 and yp == 0:
                    xp, yp = x1, y1
                cv2.line(canvas_img, (xp, yp), (x1, y1), (0, 0, 0), eraser_thickness)
                xp, yp = x1, y1

            # Color Select Mode (Index & Middle)
            elif fingers == [1, 1, 0, 0]:
                xp, yp = 0, 0
                # Draw selection pointer
                cv2.circle(frame, (x1, y1), 10, draw_color, cv2.FILLED)
                cv2.circle(frame, (x2, y2), 10, draw_color, cv2.FILLED)

                # Check if index finger is in the top UI area (y < 100)
                if y1 < 100:
                    box_w = 40 + len(colors) * 55
                    box_x = w - box_w - 20
                    for i, color in enumerate(colors):
                        cx = box_x + 60 + (i * 55)
                        cy = 50
                        if (x1 - cx)**2 + (y1 - cy)**2 <= 20**2:
                            draw_color = color

            # Draw Mode (Only Index Finger Up)
            elif fingers == [1, 0, 0, 0]:
                cv2.circle(frame, (x1, y1), 10, draw_color, cv2.FILLED)
                if xp == 0 and yp == 0:
                    xp, yp = x1, y1
                cv2.line(canvas_img, (xp, yp), (x1, y1), draw_color, brush_thickness)
                xp, yp = x1, y1
                
            else:
                xp, yp = 0, 0
        else:
            xp, yp = 0, 0

        # Masking to merge the camera frame with the drawing canvas
        gray_canvas = cv2.cvtColor(canvas_img, cv2.COLOR_BGR2GRAY)
        _, inv_mask = cv2.threshold(gray_canvas, 1, 255, cv2.THRESH_BINARY_INV)
        
        # Overlay the canvas colors onto the frame
        frame = cv2.bitwise_and(frame, frame, mask=inv_mask)
        frame = cv2.bitwise_or(frame, canvas_img)

        # Get the current window size, then fit the image to it
        # without changing the aspect ratio (so it doesn't get squished when the window is resized)
        try:
            rect = cv2.getWindowImageRect("Hand Tracking")
            win_w, win_h = rect[2], rect[3]
        except Exception:
            win_w, win_h = 0, 0

        display_frame = fit_to_window(frame, win_w, win_h)

        cv2.imshow("Hand Tracking", display_frame)

        key = cv2.waitKey(1) & 0xFF

        #if key == ord("q"):
        if key == 27:  # Esc
            break

    detector.close()
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()