import cv2
import mediapipe as mp
import time

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

class HandDetector:
    def __init__(self, maxHands=2, min_detection_confidence=0.5, min_tracking_confidence=0.5):
        self.maxHands = maxHands
        
        # Inisialisasi model menggunakan Tasks API terbaru
        options = HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path='hand_landmarker.task'),
            running_mode=VisionRunningMode.VIDEO,
            num_hands=maxHands,
            min_hand_detection_confidence=min_detection_confidence,
            min_hand_presence_confidence=min_tracking_confidence,
            min_tracking_confidence=min_tracking_confidence
        )
        
        self.landmarker = HandLandmarker.create_from_options(options)
        self.results = None
        
    def findHands(self, img, timestamp_ms, draw=True):
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=imgRGB)
        
        self.results = self.landmarker.detect_for_video(mp_image, timestamp_ms)
        
        if draw and self.results.hand_landmarks:
            for hand_landmarks in self.results.hand_landmarks:
                self.draw_landmarks(img, hand_landmarks)
        return img
        
    def draw_landmarks(self, img, landmarks):
        h, w, _ = img.shape
        
        # Menggambar tulang (garis putih)
        connections = mp.tasks.vision.HandLandmarksConnections.HAND_CONNECTIONS
        for conn in connections:
            lm_start = landmarks[conn.start]
            lm_end = landmarks[conn.end]
            x1, y1 = int(lm_start.x * w), int(lm_start.y * h)
            x2, y2 = int(lm_end.x * w), int(lm_end.y * h)
            cv2.line(img, (x1, y1), (x2, y2), (255, 255, 255), 2)
            
        # Menggambar titik pada jari (hijau)
        for lm in landmarks:
            cx, cy = int(lm.x * w), int(lm.y * h)
            cv2.circle(img, (cx, cy), 5, (0, 255, 0), cv2.FILLED)
            
    def findPosition(self, img, handNo=0):
        lmList = []
        if self.results and self.results.hand_landmarks:
            if handNo < len(self.results.hand_landmarks):
                myHand = self.results.hand_landmarks[handNo]
                h, w, c = img.shape
                for id, lm in enumerate(myHand):
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lmList.append([id, cx, cy])
        return lmList

def main():
    cap = cv2.VideoCapture(0)
    
    detector = HandDetector()
    
    while True:
        success, img = cap.read()
        if not success:
            break
            
        # Miror, hapus jika tidak ingin digunakan
        img = cv2.flip(img, 1)
            
        cTime = time.time()

        timestamp_ms = int(cTime * 1000)
        

        if hasattr(detector, 'last_timestamp') and timestamp_ms <= detector.last_timestamp:
            timestamp_ms = detector.last_timestamp + 1
        detector.last_timestamp = timestamp_ms
        
        img = detector.findHands(img, timestamp_ms)
        lmList = detector.findPosition(img)
        
        cv2.imshow("Hand Detector", img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
