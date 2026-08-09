[🇧🇷 Português](README.md) | 🇺🇸 English

---

![Image](https://github.com/user-attachments/assets/c930bf31-01d2-4b46-b383-edbbfd4d3012)

### A simple Python script to automatically organize files into categorized folders based on their extension.

---

## Features

- Organizes files by type (PDFs, images, videos, etc.)
- Automatically creates the folder structure
- Prevents file overwriting (automatically renames copies)
- Ignores directories and hidden files
- Allows choosing any folder as the target
- Error handling (permissions and exceptions)

---

## Created structure

When the script runs, the following structure will be created inside the chosen folder:

```
My Archives/
├── Pdfs/
├── Docs/
├── Presentations/
├── Spreadsheets/
├── Texts/
├── Images/
├── Videos/
├── Songs/
├── Zips/
└── Others/
```

---

## How it works

The script:

1. Iterates through all files in the selected folder
2. Identifies each file's extension
3. Moves the file to the corresponding category
4. If a file with the same name already exists:
   - Creates a copy with the suffix `_copy1`, `_copy2`, etc.
5. Unrecognized files are moved to the `Others` folder

---

## Technologies used

- Python 3
- Standard libraries:
  - `shutil`
  - `argparse`
  - `pathlib`

---

## How to use

### 1. Clone the repository

```bash
git clone https://github.com/Eliezer-M-07/file-organizer.git
cd file-organizer
```

### 2. Run the script

Organize the current folder:

```bash
python file_organizer.py
```

Create folder with custom name:

```bash
python file_organizer.py --name "My Folder Name"
```

Organize a specific folder:

```bash
python file_organizer.py --path /path/to/folder
```

Create folder with custom name and organize a specific folder:

```bash
python file_organizer.py --name "My Folder Name" --path /path/to/folder
```

---

## Arguments

| Argument | Description |
|----------|-------------|
| `--name` | Create folder with custom name (optional) |
| `--path` | Path of the folder to organize (optional) |

> If no folder name is provided, the script uses "My Archives".  
> If no path is provided, the script uses the current folder.

---

## Supported categories

| Category | Extensions |
|----------|------------|
| Pdfs | `.pdf` |
| Docs | `.docx`, `.doc`, `.odt` |
| Presentations | `.pptx`, `.ppt`, `.odp` |
| Spreadsheets | `.xlsx`, `.xls`, `.ods` |
| Texts | `.txt` |
| Images | `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.svg`, `.webp`, `.tiff`, `.ico`, `.jfif` |
| Videos | `.mp4`, `.avi`, `.mkv`, `.mov`, `.flv`, `.webm` |
| Songs | `.mp3`, `.wav`, `.aac`, `.flac`, `.ogg`, `.m4a` |
| Zips | `.zip`, `.rar`, `.7z`, `.tar`, `.gz` |

---

## Notes

- Hidden files are not moved
- Folders are not affected
- Make sure you have permission to move the files
- Open files may cause permission errors

---

## Possible future improvements

- Graphical interface (GUI)
- Support for more file types
- Custom category configuration

---

## Contributing

Feel free to open issues or submit pull requests!

---

## License

This project is licensed under the [MIT](LICENSE) license.
