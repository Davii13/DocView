import os
from datetime import datetime
from core.config import Config

class FileItem:
    def __init__(self, path):
        self.path = path
        self.name = os.path.basename(path)
        self.extension = os.path.splitext(self.name)[1].lower()
        self.category = Config.get_category(self.extension)
        
        # Stats
        stats = os.stat(path)
        self.size = stats.st_size
        self.modified = datetime.fromtimestamp(stats.st_mtime)
        
    def get_formatted_size(self):
        size = self.size
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size < 1024.0:
                return f"{size:.2f} {unit}"
            size /= 1024.0
        return f"{size:.2f} PB"

    def __repr__(self):
        return f"<FileItem {self.name} ({self.category})>"
