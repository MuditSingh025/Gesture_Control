import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 150)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def announce_action(finger_count, gesture):
    """
    Announce the action being performed.
    """
    gesture_messages = {
        "fist": "Mouse click",
        "open_palm": "Text copied",
        "thumbs_up": "Volume up",
        "thumbs_down": "Volume down",
        "peace": "Scrolling up",
        "ok": "Paste",
        "pointing": "Right click",
        "rock_on": "Undo",
        "three_fingers": "Save",
        "four_fingers": "Select all",
    }
    
    # Try gesture-specific message first
    if gesture in gesture_messages:
        speak(gesture_messages[gesture])
        return
    
    # Fallback to finger count messages
    messages = {
        0: "Mouse click",
        1: "Scrolling down",
        2: "Scrolling up",
        3: "Volume up",
        4: "Volume down",
        5: "Text copied"
    }
    speak(messages.get(finger_count, "Action executed"))
