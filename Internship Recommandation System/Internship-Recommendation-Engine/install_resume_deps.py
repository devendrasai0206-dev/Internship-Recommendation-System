#!/usr/bin/env python3
"""
Script to install resume processing dependencies.
Run this script to install the required packages for resume processing.
"""

import subprocess
import sys

def install_package(package):
    """Install a package using pip."""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✓ Successfully installed {package}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install {package}: {e}")
        return False

def main():
    """Install resume processing dependencies."""
    print("Installing resume processing dependencies...")
    print("=" * 50)
    
    packages = [
        "PyPDF2==3.0.1",
        "python-docx==1.1.0", 
        "docx2txt==0.8"
    ]
    
    success_count = 0
    for package in packages:
        if install_package(package):
            success_count += 1
    
    print("=" * 50)
    print(f"Installation complete: {success_count}/{len(packages)} packages installed successfully")
    
    if success_count == len(packages):
        print("✓ All dependencies installed successfully!")
        print("You can now run the application with resume upload functionality.")
    else:
        print("⚠ Some packages failed to install. Please check the error messages above.")
        print("You may need to install them manually or check your Python environment.")

if __name__ == "__main__":
    main()
