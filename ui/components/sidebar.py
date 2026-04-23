import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from core.config import Config

class Sidebar(ttk.Frame):
    def __init__(self, master, on_category_select):
        super().__init__(master, padding=10, bootstyle=SECONDARY)
        self.on_category_select = on_category_select
        
        # Title
        lbl = ttk.Label(self, text="Categorias", font=("Helvetica", 14, "bold"), bootstyle=(INVERSE, SECONDARY))
        lbl.pack(fill=X, pady=(0, 20))
        
        # Buttons for categories
        self.categories = ["All"] + list(Config.EXTENSIONS.keys()) + ["Others"]
        self.buttons = {}
        
        for cat in self.categories:
            btn = ttk.Button(
                self, 
                text=cat, 
                bootstyle=LINK, 
                command=lambda c=cat: self.on_category_select(c)
            )
            btn.pack(fill=X, pady=2)
            self.buttons[cat] = btn
