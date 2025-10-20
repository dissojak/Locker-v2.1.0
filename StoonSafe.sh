#!/bin/bash
# ================================
# Folder Locker Script
# Version: 1.2
# Author: Stoon
# Purpose: Create a password-protected ZIP from a folder
# How to use:
# ----------------
# macOS / Linux:
# 1. Place this script anywhere (e.g., Desktop)
# 2. Make it executable: chmod +x lock-folder.sh
# 3. Run the script: ./lock-folder.sh
# 4. When prompted, enter the full path to the folder you want to lock
#    - You can drag & drop the folder into Terminal to auto-fill the path
#    - On external drives, use /Volumes/YourDrive/FolderName (macOS)
#    - On Linux, use /media/username/YourDrive/FolderName
# 5. Enter a password for the ZIP
# 6. Choose whether to delete the original folder
#
# Windows:
# - This script cannot run on Windows
# - You can still copy the resulting ZIP to Windows
# - The ZIP file will require the password to open
#
# Note: The script itself only works on macOS and Linux
# ================================

set -e

read -p "Folder path to lock: " folder_path

# Remove surrounding quotes if any
folder_path="${folder_path%\"}"
folder_path="${folder_path#\"}"

if [ ! -d "$folder_path" ]; then
  echo "❌ Folder not found: $folder_path"
  exit 1
fi

folder_name=$(basename "$folder_path")
output_zip="${folder_name}_locked.zip"

echo "Creating password-protected ZIP..."
zip -er "$output_zip" "$folder_path"

read -p "Delete original folder? (y/N): " yn
case "$yn" in
  [Yy]*) rm -rf -- "$folder_path"; echo "Original folder deleted." ;;
  *) echo "Original folder kept." ;;
esac

echo "✅ Done! Created: $output_zip"

# ================================
# Script by Stoon – 2025
# Stay secure, keep your files locked! 🔒
# Works on macOS and Linux; the resulting ZIP can be used on Windows
# ================================
