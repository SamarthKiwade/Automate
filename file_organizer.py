"""
File Organizer
--------------
A small Python automation project that organizes files in a folder
into subfolders based on their file extensions.

How to use:
1. Install Python 3.
2. Open a terminal in the folder containing this file.
3. Run: python file_organizer.py
4. Enter the folder path when prompted.

The script previews the planned changes first and asks for confirmation.
It does not overwrite files; if a destination filename already exists,
it adds a number to the new filename.
"""

from pathlib import Path
import shutil

def organize_folder(folder_path: str) -> None:
    folder = Path(folder_path).expanduser()

    if not folder.exists() or not folder.is_dir():
        print("Error: Please enter a valid folder path.")
        return

    files = [item for item in folder.iterdir() if item.is_file()]
    if not files:
        print("No files found in this folder.")
        return

    print("\nFiles will be organized by extension:")
    for file_path in files:
        category = file_path.suffix.lower().lstrip(".") or "no_extension"
        print(f"  {file_path.name}  ->  {category}/")

    confirm = input("\nContinue? (y/n): ").strip().lower()
    if confirm != "y":
        print("No changes made.")
        return

    moved_count = 0

    for file_path in files:
        category = file_path.suffix.lower().lstrip(".") or "no_extension"
        destination_folder = folder / category
        destination_folder.mkdir(exist_ok=True)

        destination = destination_folder / file_path.name
        counter = 1
        while destination.exists():
            destination = destination_folder / f"{file_path.stem}_{counter}{file_path.suffix}"
            counter += 1

        shutil.move(str(file_path), str(destination))
        moved_count += 1

    print(f"\nDone! Organized {moved_count} file(s).")


if __name__ == "__main__":
    target_folder = input("Enter the folder path to organize: ").strip().strip('"')
    organize_folder(target_folder)
