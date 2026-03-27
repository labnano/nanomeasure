from IPython.terminal.prompts import Prompts, Token
from IPython import start_ipython
from traitlets.config.loader import Config
from .gui import GuiApp


def run_interactive_shell(gui=None):
    banner = "Nano Measure GUI mode\nType 'exit' to quit\n"

    def _gui():
        if not gui:
            app = GuiApp()
            app.run(noInteractive=True)
        else:
            print("Already running in GUI mode")
    
    class ClassicPrompt(Prompts):
        def in_prompt_tokens(self):
            return [(Token.Prompt, '>>> ')]
        def continuation_prompt_tokens(self, width=None):
            return [(Token.Prompt, '... ')]

    c = Config()
    c.TerminalInteractiveShell.prompts_class = ClassicPrompt
    c.TerminalInteractiveShell.separate_in = ''
    c.TerminalInteractiveShell.banner1 = banner
    c.TerminalInteractiveShell.enable_tip = False

    try:
        start_ipython(argv=[], config=c, user_ns={'gui': _gui})
    finally:
        if gui:
            gui.params.app_shall_exit = True