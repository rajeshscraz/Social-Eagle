import pyautogui
import time
import pyscreeze
from PIL import Image

'''
pyautogui.typewrite('Hello, World!', interval=0.1)  # Type the string "Hello, World!" with a 0.1 second interval between each character

#Hotkeys
pyautogui.hotkey('cmd', 'c')  # Press the Ctrl+C hotkey

#single key press
pyautogui.press('enter')  # Press the Enter key
pyautogui.press('tab')  # Press the Tab key
pyautogui.press('space')  # Press the Space key
pyautogui.press('backspace')  # Press the Backspace key


pyautogui.typewrite('This is a test message.', interval=0.1)  # Type the string "This is a test message." with a 0.1 second interval between each character
pytoautogui.keyUp('shift')  # Release the Shift key
'''
screenshot = pyautogui.screenshot()  # Take a screenshot of the entire screen
screenshot.save('final.png')  # Save the screenshot as "screenshot.png"
