# 🎬 Metadata Tools Suite

A professional, production-ready Python application for removing and viewing metadata from images and videos. Built with Tkinter for a clean, cross-platform GUI experience.

## ✨ Features

### 🧹 Metadata Cleaner
- **Remove metadata** from images (JPG, PNG, WebP, TIFF, BMP)
- **Remove metadata** from videos (MP4, MOV, MKV, WebM, AVI)
- **Safe processing**: Original files are never modified; cleaned copies are saved
- **Organized output**: Files automatically organized by date (YYYY-MM-DD)
- **Recursive processing**: Option to process entire folder hierarchies
- **Advanced cleanup**: Optional exiftool integration for thorough metadata removal
- **Real-time feedback**: Live progress display during processing

### 🔍 EXIF Checker
- **View all metadata** from images and videos
- **Comprehensive details**: File info, EXIF data, camera settings, GPS location
- **Formatted display**: Clean, readable metadata presentation
- **File information**: Size, modification date, absolute path
- **Universal support**: Works with all common image and video formats

## 🚀 Quick Start

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/metadata-tools.git
   cd metadata-tools
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Install system dependencies**:
   - **ffmpeg** (mandatory for video processing)
     - Windows: `choco install ffmpeg` or download from [ffmpeg.org](https://ffmpeg.org/download.html)
     - macOS: `brew install ffmpeg`
     - Linux: `sudo apt-get install ffmpeg`
   
   - **exiftool** (optional, for detailed metadata viewing)
     - Download from [exiftool.org](https://exiftool.org/)
     - Or: `choco install exiftool` / `brew install exiftool` / `sudo apt-get install exiftool`

### Running the Application

**Launch the unified suite launcher** (recommended):
```bash
python launcher.py
```

**Or launch individual tools**:
```bash
python metadata_cleaner_gui.py  # Metadata Cleaner
python exif_checker_gui.py      # EXIF Checker
```

## 📋 System Requirements

- **Python**: 3.8 or higher (tested with 3.12)
- **ffmpeg**: Required for video processing
- **Pillow**: For image processing (installed via requirements.txt)
- **Operating System**: Windows, macOS, or Linux

## 📦 Dependencies

All Python dependencies are listed in `requirements.txt`:

```
Pillow>=9.0.0       # Image processing
tqdm>=4.60.0        # Progress bars
Flask>=2.0.0        # Web framework components
Flask-CORS>=3.0.0   # Cross-origin support
```

Install with:
```bash
pip install -r requirements.txt
```

## 📂 Project Structure

```
metadata-tools/
├── launcher.py                  # Unified launcher (main entry point)
├── metadata_cleaner_gui.py      # Metadata Cleaner GUI
├── exif_checker_gui.py          # EXIF Checker GUI
├── core/                        # Core processing engine
│   ├── __init__.py
│   ├── cleaner.py              # Main cleaning logic
│   ├── image_clean.py          # Image metadata removal
│   ├── video_clean.py          # Video metadata removal
│   └── utils.py                # Utility functions
├── output/                      # Cleaned files output directory
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🎯 Usage

### Metadata Cleaner
1. Launch `launcher.py` or `metadata_cleaner_gui.py`
2. Click **"Select Files"** to choose individual files, or **"Select Folder"** for batch processing
3. Check options:
   - **Process subfolders recursively**: Process all subdirectories
   - **Use exiftool**: Enable thorough cleanup (if installed)
4. Monitor results in real-time
5. Cleaned files are automatically saved to `output/YYYY-MM-DD/`

### EXIF Checker
1. Launch `launcher.py` or `exif_checker_gui.py`
2. Click **"Select File"** to choose an image or video
3. View all embedded metadata in the results area
4. Click **"Clear"** to reset the display

## 🛡️ Safety Features

- ✅ **Original files never modified**: All processing done on copies
- ✅ **Safe duplicate handling**: Automatic numbering for duplicate filenames
- ✅ **Organized output**: Date-based folder structure for easy file management
- ✅ **Error recovery**: Comprehensive error handling with user feedback
- ✅ **Non-blocking UI**: Multi-threaded processing keeps interface responsive

## 🔧 Technical Details

### Image Processing
- Uses **Pillow** library
- Re-encodes images to remove metadata
- Preserves image quality and format
- Supports: JPG, PNG, WebP, TIFF, BMP

### Video Processing
- Uses **ffmpeg** for safe remuxing
- Removes file-level metadata
- Preserves video quality
- Supports: MP4, MOV, MKV, WebM, AVI
- Optional: Complete re-encoding for thorough cleanup

### File Organization
```
output/
├── 2025-11-16/
│   ├── image1.jpg
│   ├── image2_1.png         (duplicate handling)
│   └── video.mp4
├── 2025-11-17/
│   └── ...
```

## 🐛 Troubleshooting

### "ffmpeg not found"
- **Solution**: Install ffmpeg and restart your terminal
  ```bash
  choco install ffmpeg  # Windows
  brew install ffmpeg   # macOS
  sudo apt-get install ffmpeg  # Linux
  ```

### "exiftool metadata not showing"
- **Solution**: exiftool is optional. Install it to view detailed metadata:
  ```bash
  choco install exiftool  # Windows
  brew install exiftool   # macOS
  sudo apt-get install exiftool  # Linux
  ```

### "No files found in folder"
- Ensure the folder contains supported media files
- Check file permissions
- Try selecting files individually first

### "Processing stuck or not responding"
- The application is likely processing large files
- Wait for the status to show "Complete!"
- Check the output folder for results

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📧 Support

For issues, questions, or suggestions:
1. Check the Troubleshooting section above
2. Verify all dependencies are installed
3. Open an issue on GitHub
4. Check file permissions and available disk space

## 🎉 Features Highlight

| Feature | Metadata Cleaner | EXIF Checker |
|---------|------------------|--------------|
| View Metadata | ❌ | ✅ |
| Remove Metadata | ✅ | ❌ |
| Batch Processing | ✅ | ❌ |
| Recursive Folders | ✅ | ❌ |
| exiftool Support | ✅ | ✅ |
| Image Formats | ✅ | ✅ |
| Video Formats | ✅ | ✅ |
| Safe Processing | ✅ | N/A |
| Multi-threaded | ✅ | ✅ |

## 📊 Performance

- **Single Image**: < 1 second
- **Single Video (100MB)**: 5-15 seconds
- **Folder (100 files)**: 1-2 minutes
- **Large Video (1GB)**: 30-60 seconds

*Times vary based on file size, hardware, and ffmpeg encoding settings*

## 🔄 Version History

### v1.0.0 (Current)
- ✅ Initial release
- ✅ Metadata Cleaner with GUI
- ✅ EXIF Checker with GUI
- ✅ Unified launcher
- ✅ Cross-platform support
- ✅ Comprehensive documentation

## 🙏 Acknowledgments

- Built with [Tkinter](https://docs.python.org/3/library/tkinter.html)
- Image processing with [Pillow](https://python-pillow.org/)
- Video processing with [ffmpeg](https://ffmpeg.org/)
- Metadata extraction with [exiftool](https://exiftool.org/)

---

