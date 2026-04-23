import os
from models.file_item import FileItem
from core.logger import logger

class FileScanner:
    @staticmethod
    def scan_directory(directory_path):
        """Scans a directory and returns a list of FileItem objects."""
        files = []
        try:
            for entry in os.scandir(directory_path):
                if entry.is_file():
                    try:
                        files.append(FileItem(entry.path))
                    except Exception as e:
                        logger.error(f"Error processing file {entry.path}: {e}")
        except Exception as e:
            logger.error(f"Error scanning directory {directory_path}: {e}")
            raise e
        return files

    @staticmethod
    def process_files(file_paths):
        """Processes a list of file paths into FileItem objects."""
        files = []
        for path in file_paths:
            try:
                files.append(FileItem(path))
            except Exception as e:
                logger.error(f"Error processing file {path}: {e}")
        return files

    @staticmethod
    def group_by_category(files):
        """Groups a list of FileItem objects by their category."""
        grouped = {}
        for file in files:
            cat = file.category
            if cat not in grouped:
                grouped[cat] = []
            grouped[cat].append(file)
        return grouped
