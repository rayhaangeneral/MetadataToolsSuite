"""Professional Launcher for Metadata Tools Suite - Production Ready."""

import tkinter as tk
from tkinter import messagebox
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


class MetadataToolsLauncher:
    """Professional launcher with modern design and polished UI."""

    def __init__(self, root):
        """Initialize the launcher with optimized appearance."""
        self.root = root
        self.root.title("🎬 Metadata Tools Suite")
        self.root.geometry("750x550")
        self.root.resizable(False, False)
        self.root.configure(bg="#ffffff")
        self.root.attributes("-topmost", False)

        # Center the window on screen
        self.root.update_idletasks()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - 750) // 2
        y = (screen_height - 550) // 2
        self.root.geometry(f"+{x}+{y}")

        # Create UI
        self._create_ui()

    def _create_ui(self):
        """Create the UI layout with professional styling."""
        # Top banner with gradient effect
        banner = tk.Frame(self.root, bg="#667eea", height=130)
        banner.pack(fill=tk.X, padx=0, pady=0)
        banner.pack_propagate(False)

        # Main title
        title = tk.Label(
            banner,
            text="🎬 Metadata Tools",
            font=("Segoe UI", 36, "bold"),
            bg="#667eea",
            fg="white",
        )
        title.pack(pady=(20, 5))

        # Subtitle
        subtitle = tk.Label(
            banner,
            text="Professional metadata management suite",
            font=("Segoe UI", 11),
            bg="#667eea",
            fg="#e8ebff",
        )
        subtitle.pack(pady=(0, 10))

        # Separator line
        sep = tk.Frame(banner, bg="#5568d3", height=2)
        sep.pack(fill=tk.X, pady=(5, 0))

        # Main content area
        content = tk.Frame(self.root, bg="#ffffff")
        content.pack(fill=tk.BOTH, expand=True, padx=35, pady=30)

        # Description text
        desc = tk.Label(
            content,
            text="Select a tool to get started:",
            font=("Segoe UI", 10),
            bg="#ffffff",
            fg="#666666",
        )
        desc.pack(anchor=tk.W, pady=(0, 20))

        # Cleaner button with enhanced styling
        self.cleaner_btn = tk.Button(
            content,
            text="🧹 Metadata Cleaner",
            command=self.launch_cleaner,
            font=("Segoe UI", 12, "bold"),
            bg="#667eea",
            fg="white",
            activebackground="#5568d3",
            activeforeground="white",
            relief=tk.FLAT,
            height=2,
            cursor="hand2",
            bd=0,
        )
        self.cleaner_btn.pack(fill=tk.X, pady=(0, 12))

        # Helper text for cleaner
        cleaner_help = tk.Label(
            content,
            text="Remove metadata from images and videos safely",
            font=("Segoe UI", 9),
            bg="#ffffff",
            fg="#999999",
        )
        cleaner_help.pack(anchor=tk.W, padx=10, pady=(0, 15))

        # EXIF button with enhanced styling
        self.exif_btn = tk.Button(
            content,
            text="🔍 EXIF Checker",
            command=self.launch_exif,
            font=("Segoe UI", 12, "bold"),
            bg="#764ba2",
            fg="white",
            activebackground="#6a3f8f",
            activeforeground="white",
            relief=tk.FLAT,
            height=2,
            cursor="hand2",
            bd=0,
        )
        self.exif_btn.pack(fill=tk.X, pady=(0, 12))

        # Helper text for EXIF
        exif_help = tk.Label(
            content,
            text="View detailed metadata from your files",
            font=("Segoe UI", 9),
            bg="#ffffff",
            fg="#999999",
        )
        exif_help.pack(anchor=tk.W, padx=10, pady=(0, 15))

        # Bottom separator
        sep2 = tk.Frame(content, bg="#e8e8e8", height=1)
        sep2.pack(fill=tk.X, pady=10)

        # Exit button
        exit_btn = tk.Button(
            content,
            text="Exit",
            command=self.root.quit,
            font=("Segoe UI", 10),
            bg="#f0f0f0",
            fg="#333333",
            activebackground="#e0e0e0",
            activeforeground="#000000",
            relief=tk.FLAT,
            height=1,
            cursor="hand2",
            bd=0,
        )
        exit_btn.pack(fill=tk.X, pady=(10, 0))

    def launch_cleaner(self):
        """Launch Metadata Cleaner in a new window."""
        try:
            from metadata_cleaner_gui import MetadataCleanerGUI

            new_window = tk.Toplevel(self.root)
            new_window.transient(self.root)
            app = MetadataCleanerGUI(new_window)
        except Exception as e:
            messagebox.showerror(
                "Launch Error",
                f"Failed to launch Metadata Cleaner.\n\nDetails: {str(e)}",
                parent=self.root,
            )

    def launch_exif(self):
        """Launch EXIF Checker in a new window."""
        try:
            from exif_checker_gui import ExifCheckerGUI

            new_window = tk.Toplevel(self.root)
            new_window.transient(self.root)
            app = ExifCheckerGUI(new_window)
        except Exception as e:
            messagebox.showerror(
                "Launch Error",
                f"Failed to launch EXIF Checker.\n\nDetails: {str(e)}",
                parent=self.root,
            )


def main():
    """Entry point for the launcher application."""
    root = tk.Tk()
    app = MetadataToolsLauncher(root)
    root.mainloop()


if __name__ == "__main__":
    main()
