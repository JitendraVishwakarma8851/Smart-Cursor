import socketio
import pyautogui
import time
import sys

# Fix encoding for Windows
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())

# Configuration
SERVER_URL = 'http://localhost:3001'
SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()

# Disable pyautogui failsafe and add small pause
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.01

# Track drawing state
is_drawing = False

sio = socketio.Client()

@sio.event
def connect():
    print("Connected to server!")

@sio.event
def disconnect():
    print("Disconnected from server!")

@sio.event
def control_data(data):
    global is_drawing
    action = data.get('action')
    deltaX = data.get('deltaX', 0)
    deltaY = data.get('deltaY', 0)
    
    try:
        if action == 'move':
            current_x, current_y = pyautogui.position()
            new_x = max(0, min(SCREEN_WIDTH - 1, current_x + int(deltaX)))
            new_y = max(0, min(SCREEN_HEIGHT - 1, current_y + int(deltaY)))
            
            if is_drawing:
                pyautogui.dragTo(new_x, new_y, duration=0.01, button='left')
            else:
                pyautogui.moveTo(new_x, new_y, duration=0)
            
        elif action == 'left_click':
            pyautogui.click(button='left')
            
        elif action == 'right_click':
            pyautogui.click(button='right')
            
        elif action == 'left_down':
            is_drawing = True
            print("Drawing mode ON")
            
        elif action == 'left_up':
            is_drawing = False
            print("Drawing mode OFF")
            
        elif action == 'undo':
            pyautogui.hotkey('ctrl', 'z')
            
    except Exception as e:
        print(f"Error: {e}")

def run_client():
    while True:
        try:
            print("Connecting to server...")
            sio.connect(SERVER_URL)
            sio.wait()
        except Exception as e:
            print(f"Connection failed: {e}")
            print("Retrying in 3 seconds...")
            time.sleep(3)

if __name__ == '__main__':
    print("Smart Cursor - PC Controller Starting...")
    print(f"Screen size: {SCREEN_WIDTH}x{SCREEN_HEIGHT}")
    print("Connecting to server...")
    run_client()
