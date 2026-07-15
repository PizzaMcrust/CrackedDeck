import sys
import os
import win32event
import win32api
import winerror
from infi.systray import SysTrayIcon
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
main_proc = None

def run_main_program(systray=None):
    global main_proc
    script_path = os.path.join(BASE_DIR, "__main__.py")
    # start (or restart) the main program
    if main_proc is None or main_proc.poll() is not None:
        main_proc = subprocess.Popen([sys.executable, script_path], cwd=BASE_DIR)

def on_quit(systray):
    global main_proc
    # stop the main program when tray exits
    if main_proc is not None and main_proc.poll() is None:
        main_proc.terminate()


#This variable is used to declare multiple functions and operations to the system tray icon
menu_options = (
    ("Run Main Program", None, run_main_program),
)

systray = SysTrayIcon(
    r"C:\Users\stand\Documents\Programs\Cracked-deck\Icos\telePhone.ico",
    "Cracked Deck",
    menu_options,
    on_quit=on_quit
)

run_main_program()

# Keep tray icon running
systray.start()