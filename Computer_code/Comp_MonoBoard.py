import subprocess
import winsound
import win32api, win32con
from Functions import AudioPlay # Ensure AudioPlay is imported to initialize pyaudio
# Open serial port (match baud rate 9600)
print("Listening for keypad presses...")

def MonoBoard(pressedVal):
    import __main__
    print("MonoBoard Key Pressed:", pressedVal)
    if pressedVal == 48: # '0' key
        pass # Placeholder for future functionality
    elif pressedVal == 49:# '1' key
        subprocess.Popen(['C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe'])  # Opens Brave Browser
    elif pressedVal == 50: # '2' key
        winsound.PlaySound("SystemExclamation", winsound.SND_ALIAS)  # Plays Windows ding sound
    elif pressedVal == 51: # '3' key
        AudioPlay.playsound('Media\\AHH.mp3') # Plays a custom sound file
    elif pressedVal == 52: # '4' key
        # Back/Return
        win32api.keybd_event(win32con.VK_MENU,0)
        win32api.keybd_event(win32con.VK_LEFT,0)
        win32api.keybd_event(win32con.VK_LEFT,0, win32con.KEYEVENTF_KEYUP, 0)
        win32api.keybd_event(win32con.VK_MENU,0, win32con.KEYEVENTF_KEYUP, 0)
    elif pressedVal == 53: # '5' key
        win32api.keybd_event(win32con.VK_MENU,0)
        win32api.keybd_event(win32con.VK_RIGHT,0)
        win32api.keybd_event(win32con.VK_RIGHT,0, win32con.KEYEVENTF_KEYUP, 0)
        win32api.keybd_event(win32con.VK_MENU,0, win32con.KEYEVENTF_KEYUP, 0)
    elif pressedVal == 54: # '6' key
        pressedVal = win32api.MapVirtualKey(win32con.VK_VOLUME_UP,0) # Volume Up
        win32api.keybd_event(win32con.VK_VOLUME_UP,pressedVal)
    elif pressedVal == 55: # '7' key
        subprocess.Popen(['C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\Everything.lnk'])  # Opens Everything search tool
    elif pressedVal == 56: # '8' key
        pass # Placeholder for future functionality
    elif pressedVal == 57: # '9' key
        pressedVal = win32api.MapVirtualKey(win32con.VK_VOLUME_DOWN,0) # Volume Down
        win32api.keybd_event(win32con.VK_VOLUME_DOWN,pressedVal)
    elif pressedVal == 65: # 'A' key
        pressedVal = win32api.MapVirtualKey(win32con.VK_MEDIA_PREV_TRACK,0) # Previous track
        win32api.keybd_event(win32con.VK_MEDIA_PREV_TRACK,pressedVal)
    elif pressedVal == 66: # 'B' key
        pressedVal = win32api.MapVirtualKey(win32con.VK_MEDIA_PLAY_PAUSE,0) # Play/Pause
        win32api.keybd_event(win32con.VK_MEDIA_PLAY_PAUSE,pressedVal)
    elif pressedVal == 67: # 'C' key
        pressedVal = win32api.MapVirtualKey(win32con.VK_VOLUME_MUTE,0) # Mute/Unmute
        win32api.keybd_event(win32con.VK_VOLUME_MUTE,pressedVal)
    elif pressedVal == 68: # 'D' key
        pressedVal = win32api.MapVirtualKey(win32con.VK_MEDIA_NEXT_TRACK,0) # Next track
        win32api.keybd_event(win32con.VK_MEDIA_NEXT_TRACK,pressedVal)
    elif pressedVal == 35:
        # Alt + F4
        win32api.keybd_event(win32con.VK_MENU, 0, 0, 0)      # Press Alt
        win32api.keybd_event(win32con.VK_F4, 0, 0, 0)        # Press F4
        win32api.keybd_event(win32con.VK_F4, 0, win32con.KEYEVENTF_KEYUP, 0)  # Release F4
        win32api.keybd_event(win32con.VK_MENU, 0, win32con.KEYEVENTF_KEYUP, 0) # Release Alt
    elif pressedVal == 42:  # ASCII for '*'
        __main__.Mode = 1
        # Switch to NumBoard mode