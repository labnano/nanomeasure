import sys
from lib.iteractive import run_interactive_shell 
from lib.gui import GuiApp

def gui_mode():
    print("Running in GUI mode")

def nogui_mode():
    print("Running in command-line mode")

def main():
    if "--nogui" in sys.argv:
        run_interactive_shell()
    else:
        app = GuiApp()
        app.run()

if __name__ == "__main__":
    main()