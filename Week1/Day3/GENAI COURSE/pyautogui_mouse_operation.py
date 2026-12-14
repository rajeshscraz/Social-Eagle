import pyautogui
import time

#Mouse Operations
pyautogui.moveTo(100, 100, duration=1)  # Move the mouse to (100, 100) over 1 second

pyautogui.click(100,100)  # Click the mouse at the current position
time.sleep(1)  # Wait for 1 second
pyautogui.rightClick(100,100)  # Right-click the mouse at the current position
time.sleep(1)  # Wait for 1 second
pyautogui.doubleClick(100,100)  # Double-click the mouse at the current position
time.sleep(1)  # Wait for 1 second
pyautogui.middleClick(100,100)  # Middle-click the mouse at the current position
time.sleep(1)  # Wait for 1 second
pyautogui.scroll(10)  # Scroll up 10 units
#pyautogui.dragTo(200, 200, duration=1)  # Drag the mouse to (200, 200) over 1 second