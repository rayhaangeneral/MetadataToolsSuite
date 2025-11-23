"""Tkinter-based GUI for Metadata Cleaner - Polished and Production-Ready."""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
import threading
import os
import shutil
from datetime import datetime

from core.cleaner import process_file, gather_files


class MetadataCleanerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🎬 Metadata Cleaner")
        self.root.geometry("800x700")
        self.root.resizable(True, True)
        self.root.configure(bg="#f5f5f5")
        self.root.minsize(700, 600)
        
        # Output folder
        self.output_folder = None
        self.setup_output_folder()

        # Status variable
        self.status = tk.StringVar(value="Ready")

        # Main frame
        main_frame = tk.Frame(root, bg="#f5f5f5")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Title bar
        title_frame = tk.Frame(main_frame, bg="#667eea", height=80)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        title_frame.pack_propagate(False)
        
        title = tk.Label(
            title_frame,
            text="🎬 Metadata Cleaner",
            font=("Arial", 24, "bold"),
            bg="#667eea",
            fg="white"
        )
        title.pack(pady=10)
        
        subtitle = tk.Label(
            title_frame,
            text="Remove metadata from images and videos safely",
            font=("Arial", 10),
            bg="#667eea",
            fg="#e8ebff"
        )
        subtitle.pack()

        # Instructions
        output_name = "output"  # Just show 'output' as the folder name
        instructions = tk.Label(
            main_frame,
            text=f"Select images or videos to clean\nProcessed files saved to: {output_name}/ (organized by date)",
            font=("Arial", 10),
            justify=tk.CENTER,
            bg="#f5f5f5",
            fg="#333"
        )
        instructions.pack(pady=10)

        # Buttons frame
        button_frame = tk.Frame(main_frame, bg="#f5f5f5")
        button_frame.pack(pady=20)

        # Select files button
        self.select_files_btn = tk.Button(
            button_frame,
            text="📁 Select Files",
            command=self.select_files,
            width=20,
            height=2,
            font=("Arial", 11, "bold"),
            bg="#667eea",
            fg="white",
            activebackground="#5568d3",
            relief=tk.RAISED,
            bd=2
        )
        self.select_files_btn.pack(pady=10)

        # Select folder button
        self.select_folder_btn = tk.Button(
            button_frame,
            text="📂 Select Folder",
            command=self.select_folder,
            width=20,
            height=2,
            font=("Arial", 11, "bold"),
            bg="#764ba2",
            fg="white",
            activebackground="#6a3f8f",
            relief=tk.RAISED,
            bd=2
        )
        self.select_folder_btn.pack(pady=10)

        # Options frame
        options_frame = tk.LabelFrame(
            main_frame,
            text="Processing Options",
            font=("Arial", 10, "bold"),
            bg="#f5f5f5",
            fg="#333",
            relief=tk.GROOVE,
            borderwidth=2
        )
        options_frame.pack(pady=15, fill=tk.X)

        self.recursive_var = tk.BooleanVar()
        recursive_check = tk.Checkbutton(
            options_frame,
            text="Process subfolders recursively",
            variable=self.recursive_var,
            font=("Arial", 10),
            bg="#f5f5f5",
            activebackground="#f5f5f5"
        )
        recursive_check.pack(anchor=tk.W, padx=10, pady=5)

        self.exiftool_var = tk.BooleanVar()
        exiftool_check = tk.Checkbutton(
            options_frame,
            text="Use exiftool (if available) for thorough cleanup",
            variable=self.exiftool_var,
            font=("Arial", 10),
            bg="#f5f5f5",
            activebackground="#f5f5f5"
        )
        exiftool_check.pack(anchor=tk.W, padx=10, pady=5)

        # Status label
        status_label = tk.Label(
            main_frame,
            textvariable=self.status,
            font=("Arial", 10, "bold"),
            fg="#667eea",
            bg="#f5f5f5"
        )
        status_label.pack(pady=10)

        # Results text area with frame
        results_label = tk.Label(
            main_frame,
            text="Processing Results:",
            font=("Arial", 10, "bold"),
            bg="#f5f5f5",
            fg="#333"
        )
        results_label.pack(anchor=tk.W, pady=(10, 5))
        
        results_frame = tk.Frame(main_frame, bg="white", relief=tk.SUNKEN, bd=1)
        results_frame.pack(fill=tk.BOTH, expand=True, pady=10)

        scrollbar = tk.Scrollbar(results_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.results_text = tk.Text(
            results_frame,
            height=10,
            width=50,
            yscrollcommand=scrollbar.set,
            font=("Courier", 9),
            bg="white",
            fg="#333"
        )
        self.results_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.results_text.yview)
    
    def setup_output_folder(self):
        """Create output folder for cleaned files."""
        output_path = Path(__file__).parent.parent / "output"
        output_path.mkdir(exist_ok=True)
        self.output_folder = output_path

    def copy_to_output(self, file_path):
        """Copy file to output folder with organized structure."""
        src = Path(file_path)
        dest_dir = self.output_folder / datetime.now().strftime("%Y-%m-%d")
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest = dest_dir / src.name
        
        # Handle duplicate names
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
        files = filedialog.askopenfilenames(
            title="Select Images/Videos",
            filetypes=[
                ("All Media", "*.jpg *.jpeg *.png *.webp *.tiff *.mp4 *.mov *.mkv *.webm"),
                ("Images", "*.jpg *.jpeg *.png *.webp *.tiff"),
                ("Videos", "*.mp4 *.mov *.mkv *.webm"),
                ("All Files", "*.*")
            ]
        )
        if files:
            self.run_cleaner(files, recursive=False)

    def select_folder(self):
        folder = filedialog.askdirectory(title="Select Folder")
        if folder:
            self.run_cleaner([folder], recursive=self.recursive_var.get())

    def run_cleaner(self, paths, recursive):
        self.select_files_btn.config(state=tk.DISABLED)
        self.select_folder_btn.config(state=tk.DISABLED)
        self.results_text.delete(1.0, tk.END)

        def process():
            self.status.set(f"Processing {len(paths)} item(s)...")
            successes = 0
            failures = []

            try:
                for p in paths:
                    files = gather_files(Path(p), recursive)
                    if not files:
                        self.results_text.insert(tk.END, f"No files found in {p}\n")
                        continue

                    for f in files:
                        try:
                            # Copy file to output folder
                            output_file = self.copy_to_output(f)
                            
                            # Create args object for process_file
                            class Args:
                                backup = False
                                use_exiftool = self.exiftool_var.get()

                            # Process the copied file
                            ok, msg = process_file(output_file, Args())
                            if ok:
                                successes += 1
                                self.results_text.insert(tk.END, f"✓ {f.name}: {msg}\n")
                                self.results_text.insert(tk.END, f"  → Saved to: {output_file}\n")
                            else:
                                failures.append((f, msg))
                                self.results_text.insert(tk.END, f"✗ {f.name}: {msg}\n")
                        except Exception as e:
                            failures.append((f, str(e)))
                            self.results_text.insert(tk.END, f"✗ {f.name}: Error - {str(e)}\n")
                        
                        self.results_text.see(tk.END)
                        self.root.update()

                # Summary
                summary = f"\n{'='*50}\n✓ Successes: {successes}\n✗ Failures: {len(failures)}\n\nOutput folder:\n{self.output_folder}"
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


if __name__ == '__main__':
    root = tk.Tk()
    app = MetadataCleanerGUI(root)
    root.mainloop()
