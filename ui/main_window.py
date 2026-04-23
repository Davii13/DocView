import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import filedialog
import os

from ui.components.sidebar import Sidebar
from ui.components.file_list import FileList
from ui.components.preview_panel import PreviewPanel
from services.file_scanner import FileScanner
from core.config import Config
from core.logger import logger

class MainWindow(ttk.Window):
    def __init__(self):
        super().__init__(
            title=Config.APP_NAME,
            themename=Config.THEME,
            size=Config.WINDOW_SIZE,
            resizable=(True, True)
        )
        
        self.all_files = []
        self.current_category = "All"
        
        self._setup_ui()

    def _setup_ui(self):
        # Toolbar
        toolbar = ttk.Frame(self, padding=10, bootstyle=SECONDARY)
        toolbar.pack(fill=X)
        
        self.dir_lbl = ttk.Label(toolbar, text="Nenhum arquivo selecionado", font=("Helvetica", 10), bootstyle=(INVERSE, SECONDARY))
        self.dir_lbl.pack(side=LEFT, padx=10)
        
        btn_browse = ttk.Button(toolbar, text="Selecionar Arquivos", command=self._on_browse, bootstyle=PRIMARY)
        btn_browse.pack(side=RIGHT, padx=5)
        
        btn_folder = ttk.Button(toolbar, text="Selecionar Pasta", command=self._on_browse_directory, bootstyle=SECONDARY)
        btn_folder.pack(side=RIGHT, padx=5)

        # Paned Window for layout
        paned = ttk.PanedWindow(self, orient=HORIZONTAL)
        paned.pack(fill=BOTH, expand=YES)
        
        # Sidebar
        self.sidebar = Sidebar(paned, on_category_select=self._on_category_select)
        paned.add(self.sidebar, weight=1)
        
        # Center: File List
        self.file_list = FileList(paned, on_file_select=self._on_file_select)
        paned.add(self.file_list, weight=3)
        
        # Right: Preview Panel
        self.preview_panel = PreviewPanel(paned, main_window=self)
        paned.add(self.preview_panel, weight=3)
        
        self.paned = paned

    def _on_browse(self):
        paths = filedialog.askopenfilenames(
            title="Selecionar Arquivos",
            filetypes=[("Todos os arquivos", "*.*")]
        )
        if paths:
            self.dir_lbl.config(text=f"{len(paths)} arquivos selecionados")
            try:
                new_files = FileScanner.process_files(paths)
                self.all_files.extend(new_files)
                # Remove duplicates by path
                seen = set()
                self.all_files = [f for f in self.all_files if not (f.path in seen or seen.add(f.path))]
                self._update_display()
            except Exception as e:
                logger.error(f"Error loading files: {e}")

    def _on_browse_directory(self):
        path = filedialog.askdirectory()
        if path:
            self.dir_lbl.config(text=path)
            try:
                self.all_files = FileScanner.scan_directory(path)
                self._update_display()
            except Exception as e:
                logger.error(f"Error loading directory: {e}")

    def _on_category_select(self, category):
        self.current_category = category
        self._update_display()

    def _update_display(self):
        if self.current_category == "All":
            filtered = self.all_files
        else:
            filtered = [f for f in self.all_files if f.category == self.current_category]
        
        self.file_list.update_files(filtered)

    def _on_file_select(self, file_item):
        self.preview_panel.show_preview(file_item)

    def toggle_reading_mode(self, is_reading):
        if is_reading:
            # Hide sidebar and file list
            self.sidebar.pack_forget()
            self.file_list.pack_forget()
            # In ttk.PanedWindow, we use forget() but it might be different depending on the version
            # Let's try to just hide them from the PanedWindow
            self.paned.forget(self.sidebar)
            self.paned.forget(self.file_list)
        else:
            # Show them back
            self.paned.add(self.sidebar, weight=1)
            self.paned.add(self.file_list, weight=3)
            # Re-order if needed, but paned.add usually appends at the end. 
            # To be safe, we can clear and re-add everything
            self.paned.forget(self.preview_panel)
            self.paned.add(self.sidebar, weight=1)
            self.paned.add(self.file_list, weight=3)
            self.paned.add(self.preview_panel, weight=3)
