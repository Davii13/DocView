import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.scrolled import ScrolledText, ScrolledFrame
from services.preview_manager import PreviewManager
import os
import subprocess

from core.config import Config
from services.preview_manager import PreviewManager

class PreviewPanel(ttk.Frame):
    def __init__(self, master, main_window=None):
        super().__init__(master, padding=10)
        self.main_window = main_window
        
        self.current_file = None
        self.current_page = 0
        self.total_pages = 0
        self.zoom = Config.DEFAULT_ZOOM
        self.current_theme = "Sepia"
        
        # Reading Mode State
        self.reading_var = ttk.BooleanVar(value=False)
        
        self._setup_ui()
        self._bind_keys()

    def _setup_ui(self):
        # Header
        self.header_frame = ttk.Frame(self)
        self.header_frame.pack(fill=X, pady=(0, 10))
        
        self.header = ttk.Label(self.header_frame, text="Selecione um arquivo para visualizar", font=("Helvetica", 12, "bold"))
        self.header.pack(side=LEFT)
        
        # Reading Mode Toggle
        self.mode_toggle = ttk.Checkbutton(
            self.header_frame, 
            text="Modo Kindle", 
            bootstyle="round-toggle", 
            variable=self.reading_var,
            command=self._on_toggle_click
        )
        self.mode_toggle.pack(side=RIGHT)

        # Theme Selector (only visible in reading mode)
        self.theme_frame = ttk.Frame(self.header_frame)
        for theme_name in Config.READING_THEMES:
            btn = ttk.Button(
                self.theme_frame, 
                text=theme_name, 
                bootstyle=Config.READING_THEMES[theme_name]["btn"],
                command=lambda t=theme_name: self._change_theme(t),
                width=8
            )
            btn.pack(side=LEFT, padx=2)

        # PDF Controls Container
        self.controls_container = ttk.Frame(self)
        self.controls_container.pack(fill=X, pady=5)
        
        # Zoom Controls
        self.zoom_frame = ttk.Frame(self.controls_container)
        self.zoom_frame.pack(side=LEFT)
        
        ttk.Button(self.zoom_frame, text="-", command=self._zoom_out, bootstyle=LINK).pack(side=LEFT)
        self.zoom_lbl = ttk.Label(self.zoom_frame, text="100%", width=5)
        self.zoom_lbl.pack(side=LEFT)
        ttk.Button(self.zoom_frame, text="+", command=self._zoom_in, bootstyle=LINK).pack(side=LEFT)
        ttk.Button(self.zoom_frame, text="Reset", command=self._zoom_reset, bootstyle=LINK).pack(side=LEFT)

        # Page Controls
        self.page_frame = ttk.Frame(self.controls_container)
        self.page_frame.pack(side=RIGHT)
        
        self.prev_btn = ttk.Button(self.page_frame, text="❮", command=self._prev_page, bootstyle=SECONDARY)
        self.prev_btn.pack(side=LEFT, padx=5)
        
        self.page_lbl = ttk.Label(self.page_frame, text="Página 0 de 0")
        self.page_lbl.pack(side=LEFT, padx=10)
        
        self.next_btn = ttk.Button(self.page_frame, text="❯", command=self._next_page, bootstyle=SECONDARY)
        self.next_btn.pack(side=LEFT, padx=5)

        # Main Content Area
        self.canvas_container = ScrolledFrame(self, autohide=True)
        self.canvas_container.pack(fill=BOTH, expand=YES)
        
        self.content_frame = self.canvas_container
        self.preview_widget = None

    def _bind_keys(self):
        # Global binds for the whole window if possible, or just this widget
        self.bind_all("<Left>", lambda e: self._prev_page())
        self.bind_all("<Right>", lambda e: self._next_page())
        self.bind_all("<Prior>", lambda e: self._prev_page()) # Page Up
        self.bind_all("<Next>", lambda e: self._next_page())  # Page Down
        self.bind_all("<Control-plus>", lambda e: self._zoom_in())
        self.bind_all("<Control-minus>", lambda e: self._zoom_out())
        self.bind_all("<Control-0>", lambda e: self._zoom_reset())

    def _clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        self.preview_widget = None

    def _on_toggle_click(self):
        is_reading = self.reading_var.get()
        if self.main_window:
            self.main_window.toggle_reading_mode(is_reading)
        
        if is_reading:
            self.theme_frame.pack(side=RIGHT, padx=20)
            self._apply_theme(self.current_theme)
        else:
            self.theme_frame.pack_forget()
            self._apply_theme("Default")
            
        if self.current_file:
            self.show_preview(self.current_file, reset_page=False)

    def _change_theme(self, theme_name):
        self.current_theme = theme_name
        self._apply_theme(theme_name)
        if self.current_file:
            self.show_preview(self.current_file, reset_page=False)

    def _apply_theme(self, theme_name):
        if theme_name == "Default":
            bg = None
            fg = None
        else:
            theme = Config.READING_THEMES.get(theme_name)
            bg = theme["bg"]
            fg = theme["fg"]
        
        self.configure(background=bg)
        self.header_frame.configure(background=bg)
        self.controls_container.configure(background=bg)
        self.zoom_frame.configure(background=bg)
        self.page_frame.configure(background=bg)
        self.theme_frame.configure(background=bg)
        
        # Style labels
        for widget in [self.header, self.zoom_lbl, self.page_lbl]:
            if bg:
                widget.configure(background=bg, foreground=fg)
            else:
                widget.configure(bootstyle=DEFAULT)

    def show_preview(self, file_item, reset_page=True):
        self.current_file = file_item
        if reset_page:
            self.current_page = 0
            self.zoom = Config.DEFAULT_ZOOM
            
        self._clear_content()
        self.header.config(text=f"{file_item.name}")
        
        cat = file_item.category
        
        if cat == 'PDF':
            info = PreviewManager.get_pdf_info(file_item.path)
            self.total_pages = info['total_pages']
            self._show_pdf(file_item.path)
            self._update_controls(show_pages=True)
        elif cat == 'Images':
            self._show_image(file_item.path)
            self._update_controls(show_pages=False)
        elif cat == 'Word':
            self._show_text(PreviewManager.get_word_text(file_item.path))
            self._update_controls(show_pages=False)
        elif cat == 'Text':
            self._show_text(PreviewManager.get_text_content(file_item.path))
            self._update_controls(show_pages=False)
        elif cat == 'Excel':
            self._show_excel(file_item.path)
            self._update_controls(show_pages=False)
        else:
            self._show_placeholder("Prévia não disponível.")
            self._update_controls(show_pages=False)

    def _show_pdf(self, path):
        photo = PreviewManager.get_pdf_preview(path, page_num=self.current_page, zoom=self.zoom)
        if photo:
            lbl = ttk.Label(self.content_frame, image=photo)
            lbl.image = photo 
            lbl.pack(pady=10, anchor=CENTER)
            
            # Click to turn page
            lbl.config(cursor="hand2")
            lbl.bind("<Button-1>", lambda e: self._next_page())
            lbl.bind("<Button-3>", lambda e: self._prev_page())
            
            self.preview_widget = lbl

    def _show_image(self, path):
        # Use zoom for image too
        size = (int(1000 * self.zoom), int(1000 * self.zoom))
        photo = PreviewManager.get_image_preview(path, max_size=size)
        if photo:
            lbl = ttk.Label(self.content_frame, image=photo)
            lbl.image = photo 
            lbl.pack(pady=10, anchor=CENTER)
            self.preview_widget = lbl

    def _show_text(self, text):
        bg = None
        fg = None
        if self.reading_var.get():
            theme = Config.READING_THEMES.get(self.current_theme)
            bg = theme["bg"]
            fg = theme["fg"]
            
        txt = ScrolledText(self.content_frame, wrap=WORD, autohide=True)
        txt.insert(END, text)
        if bg:
            txt.text.configure(bg=bg, fg=fg, font=("Georgia", int(12 * self.zoom)))
        else:
            txt.text.configure(font=("Helvetica", int(10 * self.zoom)))
        txt.config(state=DISABLED)
        txt.pack(fill=BOTH, expand=YES)
        self.preview_widget = txt

    def _show_excel(self, path):
        df = PreviewManager.get_excel_data(path)
        if df is not None:
            sf = ScrolledFrame(self.content_frame, autohide=True)
            sf.pack(fill=BOTH, expand=YES)
            for j, col in enumerate(df.columns):
                ttk.Label(sf, text=str(col), font=("Helvetica", 9, "bold"), padding=5, bootstyle=SECONDARY).grid(row=0, column=j, sticky=NSEW)
            for i, row in enumerate(df.values):
                for j, val in enumerate(row):
                    ttk.Label(sf, text=str(val), padding=5).grid(row=i+1, column=j, sticky=NSEW)
            self.preview_widget = sf

    def _show_placeholder(self, message):
        lbl = ttk.Label(self.content_frame, text=message, font=("Helvetica", 10, "italic"))
        lbl.pack(expand=YES, pady=50)
        self.preview_widget = lbl

    def _update_controls(self, show_pages=True):
        if show_pages:
            self.page_frame.pack(side=RIGHT)
            self.page_lbl.config(text=f"Página {self.current_page + 1} de {self.total_pages}")
            self.prev_btn.config(state=NORMAL if self.current_page > 0 else DISABLED)
            self.next_btn.config(state=NORMAL if self.current_page < self.total_pages - 1 else DISABLED)
        else:
            self.page_frame.pack_forget()
            
        self.zoom_lbl.config(text=f"{int(self.zoom * 100)}%")

    def _zoom_in(self):
        if self.zoom < Config.MAX_ZOOM:
            self.zoom += 0.1
            self.show_preview(self.current_file, reset_page=False)

    def _zoom_out(self):
        if self.zoom > Config.MIN_ZOOM:
            self.zoom -= 0.1
            self.show_preview(self.current_file, reset_page=False)

    def _zoom_reset(self):
        self.zoom = Config.DEFAULT_ZOOM
        self.show_preview(self.current_file, reset_page=False)

    def _prev_page(self):
        if self.current_page > 0:
            self.current_page -= 1
            self.show_preview(self.current_file, reset_page=False)

    def _next_page(self):
        if self.current_page < self.total_pages - 1:
            self.current_page += 1
            self.show_preview(self.current_file, reset_page=False)

    def _open_in_system(self):
        if self.current_file:
            try:
                os.startfile(self.current_file.path)
            except Exception as e:
                logger.error(f"Error opening file {self.current_file.path}: {e}")
