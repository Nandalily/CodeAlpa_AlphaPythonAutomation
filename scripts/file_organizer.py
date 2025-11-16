#!/usr/bin/env python3
"""
File Organizer Script
Organizes files by type into different folders.
"""

import os
import shutil
from pathlib import Path
import argparse

class FileOrganizer:
    def __init__(self):
        self.file_types = {
            'images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
            'documents': ['.pdf', '.doc', '.docx', '.txt', '.xlsx'],
            'archives': ['.zip', '.rar', '.tar', '.gz'],
            'code': ['.py', '.js', '.html', '.css', '.json']
        }
    
    def organize_files(self, source_dir: str, dest_dir: str = None):
        """Organize files in source directory by type"""
        if not dest_dir:
            dest_dir = source_dir
        
        source_path = Path(source_dir)
        dest_path = Path(dest_dir)
        
        if not source_path.exists():
            print(f"Error: Source directory '{source_dir}' does not exist.")
            return
        
        # Create category directories
        for category in self.file_types.keys():
            (dest_path / category).mkdir(exist_ok=True)
        
        # Move files to appropriate directories
        moved_files = 0
        for file_path in source_path.iterdir():
            if file_path.is_file():
                file_extension = file_path.suffix.lower()
                moved = False
                
                for category, extensions in self.file_types.items():
                    if file_extension in extensions:
                        target_dir = dest_path / category
                        try:
                            shutil.move(str(file_path), str(target_dir / file_path.name))
                            print(f"Moved: {file_path.name} -> {category}/")
                            moved_files += 1
                            moved = True
                            break
                        except Exception as e:
                            print(f"Error moving {file_path.name}: {e}")
                
                if not moved:
                    other_dir = dest_path / 'other'
                    other_dir.mkdir(exist_ok=True)
                    try:
                        shutil.move(str(file_path), str(other_dir / file_path.name))
                        print(f"Moved: {file_path.name} -> other/")
                        moved_files += 1
                    except Exception as e:
                        print(f"Error moving {file_path.name}: {e}")
        
        print(f"\nOrganization complete! Moved {moved_files} files.")

def main():
    parser = argparse.ArgumentParser(description='Organize files by type')
    parser.add_argument('source_dir', help='Source directory to organize')
    parser.add_argument('-d', '--dest', help='Destination directory', default=None)
    
    args = parser.parse_args()
    
    organizer = FileOrganizer()
    organizer.organize_files(args.source_dir, args.dest)

if __name__ == "__main__":
    main()
