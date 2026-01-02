def count_fingers(hand_landmarks):
    """
    Count extended fingers with improved thumb detection.
    Returns finger count and gesture type.
    """
    fingers = []
    
    # Get wrist and thumb base for hand orientation
    wrist_x = hand_landmarks.landmark[0].x
    thumb_base_x = hand_landmarks.landmark[2].x
    
    # Determine if it's a left or right hand (thumb side)
    is_right_hand = thumb_base_x < wrist_x
    
    # Thumb detection (horizontal movement)
    if is_right_hand:
        # For right hand, thumb is extended if tip is to the right of IP joint
        if hand_landmarks.landmark[4].x > hand_landmarks.landmark[3].x:
            fingers.append(1)
        else:
            fingers.append(0)
    else:
        # For left hand, thumb is extended if tip is to the left of IP joint
        if hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x:
            fingers.append(1)
        else:
            fingers.append(0)
    
    # Other fingers (vertical movement)
    for tip in [8, 12, 16, 20]:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)
    
    finger_count = sum(fingers)
    
    # Detect specific gestures
    gesture = detect_gesture(hand_landmarks, fingers, is_right_hand)
    
    return finger_count, gesture


def detect_gesture(hand_landmarks, fingers, is_right_hand):
    """
    Detect specific hand gestures beyond just finger count.
    Returns gesture name as string.
    """
    thumb, index, middle, ring, pinky = fingers
    
    # Fist (all fingers closed)
    if sum(fingers) == 0:
        return "fist"
    
    # Open palm (all fingers open)
    if sum(fingers) == 5:
        return "open_palm"
    
    # Thumbs up (only thumb extended)
    if thumb == 1 and sum(fingers) == 1:
        return "thumbs_up"
    
    # Thumbs down (thumb down, others closed)
    if thumb == 0 and sum(fingers) == 0:
        thumb_tip_y = hand_landmarks.landmark[4].y
        thumb_base_y = hand_landmarks.landmark[2].y
        if thumb_tip_y > thumb_base_y + 0.1:  # Thumb pointing down
            return "thumbs_down"
    
    # Peace sign / Victory (index and middle extended)
    if index == 1 and middle == 1 and ring == 0 and pinky == 0:
        return "peace"
    
    # OK sign (thumb and index form circle, others extended)
    thumb_tip = hand_landmarks.landmark[4]
    index_tip = hand_landmarks.landmark[8]
    distance = ((thumb_tip.x - index_tip.x)**2 + (thumb_tip.y - index_tip.y)**2)**0.5
    if distance < 0.05 and middle == 1 and ring == 1 and pinky == 1:
        return "ok"
    
    # Pointing (only index extended)
    if index == 1 and middle == 0 and ring == 0 and pinky == 0:
        return "pointing"
    
    # Rock on / Metal (index and pinky extended)
    if index == 1 and middle == 0 and ring == 0 and pinky == 1:
        return "rock_on"
    
    # Three fingers (thumb, index, middle)
    if thumb == 1 and index == 1 and middle == 1 and ring == 0 and pinky == 0:
        return "three_fingers"
    
    # Four fingers (all except pinky)
    if thumb == 1 and index == 1 and middle == 1 and ring == 1 and pinky == 0:
        return "four_fingers"
    
    # Default: return finger count as gesture
    return f"{sum(fingers)}_fingers"
