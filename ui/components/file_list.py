import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.tableview import Tableview

class FileList(ttk.Frame):
    def __init__(self, master, on_file_select):
        super().__init__(master, padding=5)
        self.on_file_select = on_file_select
        
        # Columns: Name, Type, Size, Modified
        self.coldata = [
            {"text": "Nome", "stretch": True},
            {"text": "Tipo", "stretch": False, "width": 100},
            {"text": "Tamanho", "stretch": False, "width": 100},
            {"text": "Modificado", "stretch": False, "width": 150},
        ]
        
        self.table = Tableview(
            master=self,
            coldata=self.coldata,
            rowdata=[],
            paginated=False,
            searchable=True,
            bootstyle=PRIMARY,
            stripecolor=None,
        )
        self.table.pack(fill=BOTH, expand=YES)
        
        # Bind selection
        self.table.view.bind("<<TreeviewSelect>>", self._on_select)
        
        self.files_map = {} # To store FileItem objects mapped by row id

    def _on_select(self, event):
        selection = self.table.view.selection()
        if selection:
            item_id = selection[0]
            # Get the values of the selected row
            values = self.table.view.item(item_id, "values")
            if values:
                # We store the path in a hidden or known way. 
                # Let's use a more reliable map based on the internal Treeview IDs.
                pass
            
            # Using the internal mapping created during update_files
            if item_id in self.files_map:
                self.on_file_select(self.files_map[item_id])

    def update_files(self, files):
        self.files_map = {}
        rowdata = []
        for f in files:
            rowdata.append((f.name, f.category, f.get_formatted_size(), f.modified.strftime("%Y-%m-%d %H:%M")))
        
        self.table.build_table_data(self.coldata, rowdata)
        
        # After building, Map the internal Treeview IDs to our objects
        tree_items = self.table.view.get_children()
        for i, f in enumerate(files):
            if i < len(tree_items):
                self.files_map[tree_items[i]] = f
