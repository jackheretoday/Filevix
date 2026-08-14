# Filevix
# Private File Conversion Workshop
#
# Copyright © 2026 Jay Kshirsagar
# Developed by Jay Kshirsagar
# https://github.com/jackheretoday

import sys
import logging
from filevix.core.logger import setup_logging
from filevix.core.app_health import app_health
from filevix.plugins.plugin_api import plugin_mgr
from filevix.queue.queue_mgr import queue_mgr
from filevix.cli import cli_main
from pathlib import Path

# Converters
from filevix.converters.image import handle_image_conversion
from filevix.converters.pdf import handle_pdf_conversion
from filevix.converters.office import handle_office_conversion
from filevix.converters.media import handle_media_conversion

def run_app():
    # Setup Logging
    logger = setup_logging()
    
    # Run CLI routing
    run_gui = cli_main()
    
    # Run GUI if CLI allows
    if run_gui:
        try:
            from filevix.gui.main_window import MainWindow
            app = MainWindow()
            app.mainloop()
        except ImportError as e:
            logger.critical(f"Failed to start GUI: {e}")
            print(f"Critical Error: Failed to start GUI. Missing dependencies: {e}")

if __name__ == "__main__":
    run_app()
