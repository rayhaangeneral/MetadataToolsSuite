"""Professional EXIF Checker GUI - Polished and Optimized."""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
import threading
import subprocess
import json
from datetime import datetime

from core.cleaner import IMAGE_EXTS, VIDEO_EXTS


class ExifCheckerGUI:
    """Professional EXIF Checker with optimized UI."""

    def __init__(self, root):
        """Initialize the GUI with modern design."""
        self.root = root
        self.root.title("🔍 EXIF Metadata Checker")
        self.root.geometry("950x850")
        self.root.minsize(850, 750)
        self.root.configure(bg="#ffffff")

        # Setup grid weights
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # Status variable
        self.status = tk.StringVar(value="Ready")

        # Create main UI
        self._create_ui()

    def _create_ui(self):
        """Create the main UI layout."""
        main_container = tk.Frame(self.root, bg="#ffffff")
        main_container.grid(row=0, column=0, sticky="nsew")
        main_container.grid_rowconfigure(5, weight=1)  # Metadata area expands
        main_container.grid_columnconfigure(0, weight=1)

        # Top banner
        self._create_banner(main_container)

        # Instructions panel
        self._create_instructions_panel(main_container)

        # Action buttons
        self._create_button_section(main_container)

        # Status bar
        self._create_status_bar(main_container)

        # Metadata section
        self._create_metadata_section(main_container)

    def _create_banner(self, parent):
        """Create the top banner."""
        banner = tk.Frame(parent, bg="#764ba2", height=100)
        banner.grid(row=0, column=0, sticky="ew", padx=0, pady=0)
        banner.grid_propagate(False)

        # Title
        title = tk.Label(
            banner,
            text="🔍 EXIF Metadata Checker",
            font=("Segoe UI", 32, "bold"),
            bg="#764ba2",
            fg="white",
        )
        title.pack(pady=15)

        # Subtitle
        subtitle = tk.Label(
            banner,
            text="View metadata from images and videos",
            font=("Segoe UI", 11),
            bg="#764ba2",
            fg="#e8ebff",
        )
        subtitle.pack()

    def _create_instructions_panel(self, parent):
        """Create instructions panel."""
        instr_frame = tk.Frame(parent, bg="#f9fafb", relief=tk.FLAT)
        instr_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=15)

        instr_text = tk.Label(
            instr_frame,
            text="Select an image or video to view all embedded metadata",
            font=("Segoe UI", 10),
            bg="#f9fafb",
            fg="#555555",
            justify=tk.CENTER,
        )
        instr_text.pack(pady=10)

    def _create_button_section(self, parent):
        """Create action buttons."""
        btn_frame = tk.Frame(parent, bg="#ffffff")
        btn_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=15)
        btn_frame.grid_columnconfigure((0, 1), weight=1)

        # Select File button
        self.select_btn = tk.Button(
            btn_frame,
            text="📁 Select File",
            command=self.select_file,
            font=("Segoe UI", 11, "bold"),
            bg="#764ba2",
            fg="white",
            activebackground="#6a3f8f",
            activeforeground="white",
            relief=tk.FLAT,
            height=2,
            cursor="hand2",
        )
        self.select_btn.grid(row=0, column=0, sticky="ew", padx=(0, 10))

        # Clear button
        self.clear_btn = tk.Button(
            btn_frame,
            text="🗑️ Clear",
            command=self.clear_metadata,
            font=("Segoe UI", 11, "bold"),
            bg="#667eea",
            fg="white",
            activebackground="#5568d3",
            activeforeground="white",
            relief=tk.FLAT,
            height=2,
            cursor="hand2",
        )
        self.clear_btn.grid(row=0, column=1, sticky="ew", padx=(10, 0))

    def _create_status_bar(self, parent):
        """Create status bar."""
        status_frame = tk.Frame(parent, bg="#f0f0f0", height=40)
        status_frame.grid(row=3, column=0, sticky="ew", padx=0, pady=0)
        status_frame.grid_propagate(False)

        status_label = tk.Label(
            status_frame,
            textvariable=self.status,
            font=("Segoe UI", 10, "bold"),
            fg="#764ba2",
            bg="#f0f0f0",
        )
        status_label.pack(padx=20, pady=8, anchor=tk.W)

    def _create_metadata_section(self, parent):
        """Create metadata display area."""
        metadata_header = tk.Label(
            parent,
            text="File Metadata",
            font=("Segoe UI", 10, "bold"),
            bg="#ffffff",
            fg="#333333",
        )
        metadata_header.grid(row=4, column=0, sticky="w", padx=20, pady=(15, 5))

        # Metadata frame with border
        metadata_container = tk.Frame(parent, bg="#ffffff", relief=tk.FLAT, bd=1)
        metadata_container.grid(row=5, column=0, sticky="nsew", padx=20, pady=(0, 20))
        metadata_container.grid_rowconfigure(0, weight=1)
        metadata_container.grid_columnconfigure(0, weight=1)

        # Text widget with scrollbar
        self.metadata_text = tk.Text(
            metadata_container,
            font=("Consolas", 9),
            bg="#fafafa",
            fg="#333333",
            wrap=tk.WORD,
            relief=tk.FLAT,
            bd=0,
            padx=10,
            pady=10,
        )
        self.metadata_text.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)

        scrollbar = ttk.Scrollbar(
            metadata_container,
            orient=tk.VERTICAL,
            command=self.metadata_text.yview,
        )
        scrollbar.grid(row=0, column=1, sticky="ns", padx=0, pady=0)
        self.metadata_text.config(yscrollcommand=scrollbar.set)

    def select_file(self):
        """Open file selection dialog."""
        file = filedialog.askopenfilename(
            title="Select Image or Video",
            filetypes=[
                (
                    "All Media",
                    "*.jpg *.jpeg *.png *.webp *.tiff *.mp4 *.mov *.mkv *.webm *.avi",
                ),
                ("Images", "*.jpg *.jpeg *.png *.webp *.tiff"),
                ("Videos", "*.mp4 *.mov *.mkv *.webm *.avi"),
                ("All Files", "*.*"),
            ],
        )
        if file:
            self.check_metadata(file)

    def check_metadata(self, file_path):
        """Check metadata of the file."""
        self.select_btn.config(state=tk.DISABLED)
        self.clear_btn.config(state=tk.DISABLED)
        self.metadata_text.delete(1.0, tk.END)

        def process():
            """Background processing."""
            try:
                file_obj = Path(file_path)
                self.status.set(f"Analyzing {file_obj.name}...")
                self.root.update()

                metadata = self.extract_metadata(file_path)

                # Display file information
                self.metadata_text.insert(
                    tk.END,
                    f"{'File Information':-^80}\n\n",
                )
                self.metadata_text.insert(tk.END, f"Name:     {file_obj.name}\n")
                self.metadata_text.insert(
                    tk.END, f"Path:     {file_obj.absolute()}\n"
                )
                self.metadata_text.insert(
                    tk.END, f"Size:     {self._format_size(file_obj.stat().st_size)}\n"
                )
                self.metadata_text.insert(
                    tk.END,
                    f"Modified: {datetime.fromtimestamp(file_obj.stat().st_mtime)}\n",
                )
                self.metadata_text.insert(tk.END, f"\n{'Metadata':-^80}\n\n")

                if metadata:
                    for key, value in metadata.items():
                        self.metadata_text.insert(tk.END, f"{key}: {value}\n")
                else:
                    self.metadata_text.insert(
                        tk.END,
                        "No metadata found or exiftool not installed.\n\n",
                    )
                    self.metadata_text.insert(
                        tk.END,
                        "To view detailed metadata, install exiftool:\n"
                        "  • Download: https://exiftool.org\n"
                        "  • Or use: choco install exiftool (Windows)\n"
                        "  • Or use: brew install exiftool (macOS)\n",
                    )

                self.status.set("Complete!")

            except Exception as e:
                self.metadata_text.insert(tk.END, f"Error: {str(e)}\n")
                self.status.set(f"Error: {str(e)}")
            finally:
                self.select_btn.config(state=tk.NORMAL)
                self.clear_btn.config(state=tk.NORMAL)

        thread = threading.Thread(target=process, daemon=True)
        thread.start()

    def extract_metadata(self, file_path):
        """Extract metadata using exiftool."""
        try:
            result = subprocess.run(
                ["exiftool", "-j", file_path],
                capture_output=True,
                text=True,
                timeout=10,
            )

            if result.returncode == 0 and result.stdout:
                data = json.loads(result.stdout)
                if data and isinstance(data, list) and len(data) > 0:
                    return data[0]
        except (FileNotFoundError, subprocess.TimeoutExpired, json.JSONDecodeError):
            pass

        return {}

    def clear_metadata(self):
        """Clear the metadata display."""
        self.metadata_text.delete(1.0, tk.END)
        self.status.set("Ready")

    @staticmethod
    def _format_size(size_bytes):
        """Format bytes to human readable size."""
        for unit in ["B", "KB", "MB", "GB"]:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} TB"


def main():
    """Entry point for the application."""
    root = tk.Tk()
    app = ExifCheckerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
