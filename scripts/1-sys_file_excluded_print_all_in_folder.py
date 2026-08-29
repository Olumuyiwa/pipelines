# Run this script with:
#     
#     python scripts/1-sys_file_excluded_print_all_in_folder.py ../perfume-mvp scripts/output/perfume_output.txt
#     python scripts/1-sys_file_excluded_print_all_in_folder.py backend scripts/output/src_code.txt
#    generate src_code, run test and merge code and log together in a single file
#    python 1-sys_file_excluded_print_all_in_folder.py . unscoped/results.txt ; rm test.db && date > test11.txt && pytest >> test11.txt ; cat scripts/output/src_code3.txt >> test11.txt 
# This script skips folders/files: .git, .gitignore, __pycache__, node_modules, venv

import os
import sys
# optional directories - ,'.pytest_cache'
EXCLUDED_DIRS = {'venv', 'node_modules', '__pycache__', '.git', 'scripts'} 
EXCLUDED_FILES = {'.gitignore', 'readme.md', 'README.md'}

def is_path_excluded(path):
    parts = path.split(os.sep)
    return any(part in EXCLUDED_DIRS for part in parts)

def print_folder_contents(folder_path, output_stream=None):
    for root, dirs, files in os.walk(folder_path):
        # ✅ Skip any root folder that has .git, venv, etc. in the full path
        if is_path_excluded(root):
            continue

        # ✅ Also remove excluded dirs from the walk
        dirs[:] = [d for d in dirs if d not in EXCLUDED_DIRS]

        for name in files:
            if name in EXCLUDED_FILES:
                continue

            file_path = os.path.join(root, name)

            if is_path_excluded(file_path):
                continue

            header = f"\n--- File: {file_path} ---\n\n"
            if output_stream:
                output_stream.write(header)
            print(header, end="")

            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read() + "\n"
                    if output_stream:
                        output_stream.write(content)
                    print(content, end="")
            except Exception as e:
                error_msg = f"Could not read file: {e}\n"
                if output_stream:
                    output_stream.write(error_msg)
                print(error_msg, end="")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python print_all_in_folder.py <folder_path> [output_file]")
        sys.exit(1)

    folder = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    if not os.path.isdir(folder):
        print(f"Error: '{folder}' is not a valid folder.")
        sys.exit(1)

    if output_file:
        with open(output_file, 'w', encoding='utf-8') as out:
            print_folder_contents(folder, out)
        print(f"✅ Output written to {output_file}")
    else:
        print_folder_contents(folder)
