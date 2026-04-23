import os

class Config:
    APP_NAME = "File Viewer Organizer"
    THEME = "darkly"  # Valid ttkbootstrap themes: darkly, flatly, cosmo, etc.
    WINDOW_SIZE = (1200, 800)
    
    # Supported Extensions
    EXTENSIONS = {
        'PDF': ['.pdf'],
        'Word': ['.docx', '.doc'],
        'Excel': ['.xlsx', '.xls', '.csv'],
        'Images': ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp'],
        'Text': ['.txt', '.log', '.py', '.js', '.html', '.css', '.json']
    }
    
    @staticmethod
    def get_category(extension):
        ext = extension.lower()
        for category, extensions in Config.EXTENSIONS.items():
            if ext in extensions:
                return category
        return 'Others'

    # Logging
    LOG_FILE = os.path.join(os.getcwd(), "app.log")

    # Reading Mode Settings
    READING_THEMES = {
        "Sepia": {"bg": "#f4ecd8", "fg": "#5b4636", "btn": "warning"},
        "Dark": {"bg": "#1a1a1a", "fg": "#e0e0e0", "btn": "dark"},
        "Paper": {"bg": "#ffffff", "fg": "#1a1a1a", "btn": "light"},
    }
    DEFAULT_ZOOM = 1.5
    MIN_ZOOM = 0.5
    MAX_ZOOM = 3.0
