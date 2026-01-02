import cv2
import mediapipe as mp
import time

from gesture_recognition import count_fingers
from actions import perform_action
from voice_feedback import announce_action


cap = cv2.VideoCapture(0)


mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

prev_fingers = -1
prev_gesture = ""
last_action_time = 0
cooldown = 0.3 

print("Gesture Control Started. Press ESC to exit.")

while True:
    success, img = cap.read()
    if not success:
        print("Camera not accessible")
        break

    img = cv2.flip(img, 1)
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(
                img, handLms, mp_hands.HAND_CONNECTIONS
            )

            finger_count, gesture = count_fingers(handLms)
            current_time = time.time()
            
            # Display gesture info on screen
            cv2.putText(img, f"Fingers: {finger_count} | Gesture: {gesture}", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

            if (
                (finger_count != prev_fingers or gesture != prev_gesture)
                and current_time - last_action_time > cooldown
            ):
                perform_action(finger_count, gesture)
                announce_action(finger_count, gesture)
                prev_fingers = finger_count
                prev_gesture = gesture
                last_action_time = current_time

    cv2.imshow("Advanced Gesture Control System", img)

    
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
