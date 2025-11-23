#!/usr/bin/env python3
"""Launch the Metadata Cleaner GUI application."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui.app import MetadataCleanerGUI
import tkinter as tk

if __name__ == '__main__':
    root = tk.Tk()
    app = MetadataCleanerGUI(root)
    root.mainloop()
