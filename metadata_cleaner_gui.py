"""Professional Metadata Cleaner GUI - Polished and Optimized."""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
import threading
import shutil
from datetime import datetime

from core.cleaner import process_file, gather_files


class MetadataCleanerGUI:
    """Professional Metadata Cleaner with optimized UI."""

    def __init__(self, root):
        """Initialize the GUI with modern design."""
        self.root = root
        self.root.title("🎬 Metadata Cleaner")
        self.root.geometry("950x850")
        self.root.minsize(850, 750)
        self.root.configure(bg="#ffffff")

        # Setup grid weights for responsive layout
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # Status variable
        self.status = tk.StringVar(value="Ready")

        # Output folder setup
        self.output_folder = None
        self.setup_output_folder()

        # Create main container
        self._create_ui()

    def _create_ui(self):
        """Create the main UI layout."""
        main_container = tk.Frame(self.root, bg="#ffffff")
        main_container.grid(row=0, column=0, sticky="nsew")
        main_container.grid_rowconfigure(6, weight=1)  # Results expand
        main_container.grid_columnconfigure(0, weight=1)

        # Top banner
        self._create_banner(main_container)

        # Instructions panel
        self._create_instructions_panel(main_container)

        # Action buttons
        self._create_button_section(main_container)

        # Options section
        self._create_options_section(main_container)

        # Status bar
        self._create_status_bar(main_container)

        # Results section
        self._create_results_section(main_container)

    def _create_banner(self, parent):
        """Create the top banner."""
        banner = tk.Frame(parent, bg="#667eea", height=100)
        banner.grid(row=0, column=0, sticky="ew", padx=0, pady=0)
        banner.grid_propagate(False)

        # Title
        title = tk.Label(
            banner,
            text="🎬 Metadata Cleaner",
            font=("Segoe UI", 32, "bold"),
            bg="#667eea",
            fg="white",
        )
        title.pack(pady=15)

        # Subtitle
        subtitle = tk.Label(
            banner,
            text="Remove metadata from images and videos safely",
            font=("Segoe UI", 11),
            bg="#667eea",
            fg="#e8ebff",
        )
        subtitle.pack()

    def _create_instructions_panel(self, parent):
        """Create instructions panel."""
        instr_frame = tk.Frame(parent, bg="#f9fafb", relief=tk.FLAT)
        instr_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=15)

        instr_text = tk.Label(
            instr_frame,
            text="Select images or videos to remove metadata  •  Output saved to output/YYYY-MM-DD/",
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

        # Select Files button
        self.select_files_btn = tk.Button(
            btn_frame,
            text="📁 Select Files",
            command=self.select_files,
            font=("Segoe UI", 11, "bold"),
            bg="#667eea",
            fg="white",
            activebackground="#5568d3",
            activeforeground="white",
            relief=tk.FLAT,
            height=2,
            cursor="hand2",
        )
        self.select_files_btn.grid(row=0, column=0, sticky="ew", padx=(0, 10))

        # Select Folder button
        self.select_folder_btn = tk.Button(
            btn_frame,
            text="📂 Select Folder",
            command=self.select_folder,
            font=("Segoe UI", 11, "bold"),
            bg="#764ba2",
            fg="white",
            activebackground="#6a3f8f",
            activeforeground="white",
            relief=tk.FLAT,
            height=2,
            cursor="hand2",
        )
        self.select_folder_btn.grid(row=0, column=1, sticky="ew", padx=(10, 0))

    def _create_options_section(self, parent):
        """Create options section."""
        opt_frame = tk.LabelFrame(
            parent,
            text="Processing Options",
            font=("Segoe UI", 10, "bold"),
            bg="#ffffff",
            fg="#333333",
            relief=tk.FLAT,
            borderwidth=1,
            padx=15,
            pady=12,
        )
        opt_frame.grid(row=3, column=0, sticky="ew", padx=20, pady=10)

        self.recursive_var = tk.BooleanVar()
        recursive_cb = tk.Checkbutton(
            opt_frame,
            text="Process subfolders recursively",
            variable=self.recursive_var,
            font=("Segoe UI", 10),
            bg="#ffffff",
            activebackground="#ffffff",
            activeforeground="#333333",
            selectcolor="#ffffff",
        )
        recursive_cb.pack(anchor=tk.W, pady=5)

        self.exiftool_var = tk.BooleanVar()
        exiftool_cb = tk.Checkbutton(
            opt_frame,
            text="Use exiftool (if available) for thorough cleanup",
            variable=self.exiftool_var,
            font=("Segoe UI", 10),
            bg="#ffffff",
            activebackground="#ffffff",
            activeforeground="#333333",
            selectcolor="#ffffff",
        )
        exiftool_cb.pack(anchor=tk.W, pady=5)

    def _create_status_bar(self, parent):
        """Create status bar."""
        status_frame = tk.Frame(parent, bg="#f0f0f0", height=40)
        status_frame.grid(row=4, column=0, sticky="ew", padx=0, pady=0)
        status_frame.grid_propagate(False)

        status_label = tk.Label(
            status_frame,
            textvariable=self.status,
            font=("Segoe UI", 10, "bold"),
            fg="#667eea",
            bg="#f0f0f0",
        )
        status_label.pack(padx=20, pady=8, anchor=tk.W)

    def _create_results_section(self, parent):
        """Create results display area."""
        results_header = tk.Label(
            parent,
            text="Processing Results",
            font=("Segoe UI", 10, "bold"),
            bg="#ffffff",
            fg="#333333",
        )
        results_header.grid(row=5, column=0, sticky="w", padx=20, pady=(15, 5))

        # Results frame with border
        results_container = tk.Frame(parent, bg="#ffffff", relief=tk.FLAT, bd=1)
        results_container.grid(row=6, column=0, sticky="nsew", padx=20, pady=(0, 20))
        results_container.grid_rowconfigure(0, weight=1)
        results_container.grid_columnconfigure(0, weight=1)

        # Text widget with scrollbar
        self.results_text = tk.Text(
            results_container,
            font=("Consolas", 9),
            bg="#fafafa",
            fg="#333333",
            wrap=tk.WORD,
            relief=tk.FLAT,
            bd=0,
            padx=10,
            pady=10,
        )
        self.results_text.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)

        scrollbar = ttk.Scrollbar(
            results_container,
            orient=tk.VERTICAL,
            command=self.results_text.yview,
        )
        scrollbar.grid(row=0, column=1, sticky="ns", padx=0, pady=0)
        self.results_text.config(yscrollcommand=scrollbar.set)

    def setup_output_folder(self):
        """Create output folder for cleaned files."""
        output_path = Path(__file__).parent / "output"
        output_path.mkdir(exist_ok=True)
        self.output_folder = output_path

    def copy_to_output(self, file_path):
        """Copy file to output folder."""
        src = Path(file_path)
        dest_dir = self.output_folder / datetime.now().strftime("%Y-%m-%d")
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest = dest_dir / src.name

        if dest.exists():
            name_parts = src.stem, src.suffix
            counter = 1
            while dest.exists():
                new_name = f"{name_parts[0]}_{counter}{name_parts[1]}"
                dest = dest_dir / new_name
                counter += 1

        shutil.copy2(src, dest)
        return dest

    def select_files(self):
        """Open file selection dialog."""
        files = filedialog.askopenfilenames(
            title="Select Images/Videos",
            filetypes=[
                ("All Media", "*.jpg *.jpeg *.png *.webp *.tiff *.mp4 *.mov *.mkv *.webm"),
                ("Images", "*.jpg *.jpeg *.png *.webp *.tiff"),
                ("Videos", "*.mp4 *.mov *.mkv *.webm"),
                ("All Files", "*.*"),
            ],
        )
        if files:
            self.run_cleaner(files, recursive=False)

    def select_folder(self):
        """Open folder selection dialog."""
        folder = filedialog.askdirectory(title="Select Folder")
        if folder:
            self.run_cleaner([folder], recursive=self.recursive_var.get())

    def run_cleaner(self, paths, recursive):
        """Process selected files or folders."""
        self.select_files_btn.config(state=tk.DISABLED)
        self.select_folder_btn.config(state=tk.DISABLED)
        self.results_text.delete(1.0, tk.END)

        def process():
            """Background processing."""
            self.status.set(f"Processing {len(paths)} item(s)...")
            successes = 0
            failures = []

            try:
                for p in paths:
                    files = gather_files(Path(p), recursive)
                    if not files:
                        msg = f"No files found in {p}\n"
                        self.results_text.insert(tk.END, msg)
                        continue

                    for f in files:
                        try:
                            output_file = self.copy_to_output(f)
                            
                            class Args:
                                backup = False
                                use_exiftool = self.exiftool_var.get()

                            ok, msg = process_file(output_file, Args())
                            if ok:
                                successes += 1
                                self.results_text.insert(
                                    tk.END, f"✓ {f.name}: {msg}\n"
                                )
                                self.results_text.insert(
                                    tk.END,
                                    f"  → Saved to: {output_file}\n\n",
                                )
                            else:
                                failures.append((f, msg))
                                self.results_text.insert(
                                    tk.END, f"✗ {f.name}: {msg}\n\n"
                                )
                        except Exception as e:
                            failures.append((f, str(e)))
                            self.results_text.insert(
                                tk.END, f"✗ {f.name}: Error - {str(e)}\n\n"
                            )

                        self.results_text.see(tk.END)
                        self.root.update()

                # Summary
                summary = f"\n{'─'*50}\nSuccesses: {successes}  |  Failures: {len(failures)}\nOutput: {self.output_folder}\n{'─'*50}"
                self.results_text.insert(tk.END, summary)
                self.status.set("Complete!")

            except Exception as e:
                self.results_text.insert(tk.END, f"\nError: {e}\n")
                self.status.set(f"Error: {e}")
            finally:
                self.select_files_btn.config(state=tk.NORMAL)
                self.select_folder_btn.config(state=tk.NORMAL)

        thread = threading.Thread(target=process, daemon=True)
        thread.start()


def main():
    """Entry point for the application."""
    root = tk.Tk()
    app = MetadataCleanerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
