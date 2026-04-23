import sys
from ui.main_window import MainWindow
from core.logger import logger

def main():
    try:
        logger.info("Iniciando File Viewer Organizer...")
        app = MainWindow()
        app.mainloop()
        
        # Cleanup
        from services.preview_manager import PreviewManager
        PreviewManager.clear_cache()
    except Exception as e:
        logger.critical(f"Falha catastrfica na inicializao: {e}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    main()
