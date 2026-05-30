from infi.systray import SysTrayIcon
import subprocess
import sys
import os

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
        main_proc.terminate()     # or main_proc.kill()
        # optionally wait a bit:6
        # main_proc.wait(timeout=5)

menu_options = (
    ("Run Main Program", None, run_main_program),
)

systray = SysTrayIcon(
    "C:\\Users\\stand\\Documents\\Programs\\Cracked-deckIcos\\telePhone.ico",
    "Cracked Deck",
    menu_options,
    on_quit=on_quit,  # hook quit
)

# Run once automatically on startup
run_main_program()

# Keep tray icon running
systray.start()