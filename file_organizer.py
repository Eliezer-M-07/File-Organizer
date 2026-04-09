import shutil
import argparse
from pathlib import Path


def valid_path(value: str) -> Path:
    path = Path(value)
    if not path.exists():
        raise argparse.ArgumentTypeError(f"Path not found: '{value}'")
    if not path.is_dir():
        raise argparse.ArgumentTypeError(f"'{value}' is not a directory.")
    return path


def parse_args():
    parser = argparse.ArgumentParser(description="Organize files into categories.")
    parser.add_argument(
        "--name",
        default="My Archives",
        help="Name of the folder to organize files into (default: 'My Archives')"
    )
    parser.add_argument(
        "--path",
        default=Path.cwd(),
        type=valid_path,
        help="Path of the folder to organize (default: current folder)"
    )
    return parser.parse_args()


categories = {
    "Pdfs": [".pdf"],
    "Docs": [".docx", ".doc", ".odt"],
    "Presentations": [".pptx", ".ppt", ".odp"],
    "Spreadsheets": [".xlsx", ".xls", ".ods"],
    "Texts": [".txt"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".tiff", ".ico", ".jfif"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov", ".flv", ".webm"],
    "Songs": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"],
    "Zips": [".zip", ".rar", ".7z", ".tar", ".gz"],
}


def organize_files(folder_name: str, actual_path: Path) -> None:
    counter = 0
    others_counter = 0

    archive_dir = actual_path / folder_name
    archive_dir.mkdir(exist_ok=True)

    for dir_name in list(categories.keys()) + ["Others"]:
        (archive_dir / dir_name).mkdir(exist_ok=True)

    for file in actual_path.iterdir():
        
        if file.name == "file_organizer.py":
            continue

        if file.is_dir() or file.name.startswith("."):
            continue

        match_found = None

        for category, extensions in categories.items():
            if file.suffix.lower() in extensions:
                match_found = category
                break

        if match_found is None:
            match_found = "Others"
            others_counter += 1

        destiny = archive_dir / match_found / file.name

        counter_copy = 1
        while destiny.exists():
            destiny = archive_dir / match_found / f"{file.stem}_copy{counter_copy}{file.suffix}"
            counter_copy += 1

        try:
            shutil.move(str(file), str(destiny))
            counter += 1
        except PermissionError:
            print(f"Permission denied while moving {file.name}. Please check if the file is open or if you have the necessary permissions.")
        except Exception as e:
            print(f"Error occurred while moving {file.name}: {e}")

    if counter == 0:
        print("No files were found to organize.")
    else:
        print(f"{counter} files have been organized in '{folder_name}' folder.")
        if others_counter > 0:
            print(f"{others_counter} files were moved to the 'Others' category.")


if __name__ == "__main__":
    args = parse_args()
    organize_files(args.name, args.path)