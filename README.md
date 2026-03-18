Duplicate File Finder (Python)

A Python tool that scans folders to detect and remove duplicate files using SHA256 hashing.

This project helps you clean up storage by finding identical files based on their content, not just filename.

Features

Scan any folder

Detect duplicate files

Uses SHA256 hashing

Shows original and duplicate files

Option to delete duplicate files safely

Simple command line interface

How It Works

The program generates a SHA256 hash for every file.

If two files produce the same hash, they are identical.

Example:

Original : photo.jpg
Duplicate: photo_copy.jpg

The user can choose whether to delete the duplicate file.

Technologies Used

Python

hashlib

os module

Project Structure
duplicate-file-finder
│
├── finder.py
├── README.md
How to Run

Clone the repository:

git clone https://github.com/deepak-pro77/Duplicate-File-Finder.git

Go to project folder:

cd Duplicate-File-Finder

Run the program:

python finder.py

Enter the folder path when prompted.

Example Output
Duplicate Found!

Original : photo.jpg
Duplicate: photo_copy.jpg

Delete duplicate? (y/n)
Author

Deepak
Python Developer 

GitHub:
https://github.com/deepak-pro77/Duplicate-File-Finder.git