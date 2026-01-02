import pyautogui
import os

def perform_action(finger_count, gesture):
    """
    Perform action based on finger count and gesture type.
    """
    # Map gestures to actions
    gesture_actions = {
        "fist": lambda: pyautogui.click(),
        "open_palm": lambda: pyautogui.hotkey("ctrl", "c"),  # Copy
        "thumbs_up": lambda: pyautogui.press("volumeup"),
        "thumbs_down": lambda: pyautogui.press("volumedown"),
        "peace": lambda: pyautogui.scrRequest (400),  # Scroll up
        "ok": lambda: pyautogui.hotkey("ctrl", "v"),  # Paste
        "pointing": lambda: pyautogui.rightClick(),  # Right click
        "rock_on": lambda: pyautogui.hotkey("ctrl", "z"),  # Undo
        "three_fingers": lambda: pyautogui.hotkey("ctrl", "s"),  # Save
        "four_fingers": lambda: pyautogui.hotkey("ctrl", "a"),  # Select all
    }
    
    # Try gesture-specific action first
    if gesture in gesture_actions:
        try:
            gesture_actions[gesture]()
            return
        except:
            pass
    
    # Fallback to finger count actions
    if finger_count == 0:
        pyautogui.click()
    elif finger_count == 1:
        pyautogui.scroll(-400)  # Scroll down
    elif finger_count == 2:
        pyautogui.scroll(400)  # Scroll up
    elif finger_count == 3:
        pyautogui.press("volumeup")
    elif finger_count == 4:
        pyautogui.press("volumedown")
    elif finger_count == 5:
        pyautogui.hotkey("ctrl", "c")  # Copy
