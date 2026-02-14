import os
import shutil

folder_path = r"__Folder location__"  
#insert here the location of the folder you want to organize
# #eg:-"C:\Users\Malshan\Documents\GitHub\python-file-organizer-2\files"

images = [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg", ".webp"]
videos = [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm", ".mpeg"]
documents = [
    ".pdf",
    ".txt",
    ".doc",
    ".docx",
    ".ppt",
    ".pptx",
    ".xls",
    ".xlsx",
    ".odt",
    ".rtf",
]
audio = [".mp3", ".wav", ".aac", ".flac", ".ogg", ".wma", ".m4a"]
archives = [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".iso"]
code_files = [
    ".py",
    ".java",
    ".c",
    ".cpp",
    ".js",
    ".html",
    ".css",
    ".php",
    ".rb",
    ".ts",
    ".cs",
]
fonts = [".ttf", ".otf", ".woff", ".woff2"]
system_files = [".exe", ".dll", ".ini", ".bat", ".sys", ".cfg"]
ebooks = [".epub", ".mobi", ".azw", ".fb2"]

items_list = os.listdir(folder_path)

for item in items_list:
    full_path = os.path.join(folder_path, item)

    if os.path.isfile(full_path):
        name, ext = os.path.splitext(item)
        ext = ext.lower()

        if ext in images:
            target_folder = "Images"
        elif ext in videos:
            target_folder = "Videos"
        elif ext in documents:
            target_folder = "Documents"
        elif ext in audio:
            target_folder = "Audio"
        elif ext in archives:
            target_folder = "Archives"
        elif ext in code_files:
            target_folder = "Code Files"
        elif ext in fonts:
            target_folder = "Fonts"
        elif ext in system_files:
            target_folder = "System Files"
        elif ext in ebooks:
            target_folder = "Ebooks"
        else:
            target_folder = "Others"

        folder_full_path = os.path.join(folder_path, target_folder)

        if not os.path.exists(folder_full_path):
            os.makedirs(folder_full_path, exist_ok=True)


        destination_path = os.path.join(folder_full_path, item)
        shutil.move(full_path, destination_path)

print("Files are organized successfully")
