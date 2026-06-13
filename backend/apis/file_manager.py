import os
import sys
import shutil
import glob
sys.path.append("E:/JARVIS")
from dotenv import load_dotenv

load_dotenv("config/.env")

def find_file(filename):
    try:
        search_paths = [
            "C:/Users",
            "D:/",
            "E:/",
        ]

        found_files = []
        for path in search_paths:
            if os.path.exists(path):
                for root, dirs, files in os.walk(path):
                    # Skip system folders
                    dirs[:] = [d for d in dirs if d not in
                               ['Windows', 'Program Files',
                                'Program Files (x86)', '$Recycle.Bin']]
                    for file in files:
                        if filename.lower() in file.lower():
                            found_files.append(os.path.join(root, file))
                    if len(found_files) >= 5:
                        break

        if found_files:
            result = f"Found {len(found_files)} files Sir! "
            for f in found_files[:3]:
                result += f"{f}. "
            return result
        else:
            return f"Could not find {filename} Sir!"

    except Exception as e:
        return f"File search error Sir! {str(e)}"

def create_folder(folder_path):
    try:
        os.makedirs(folder_path, exist_ok=True)
        return f"Folder created Sir! {folder_path}"
    except Exception as e:
        return f"Folder creation error Sir! {str(e)}"

def list_files(folder_path):
    try:
        if not os.path.exists(folder_path):
            return f"Folder not found Sir! {folder_path}"

        files = os.listdir(folder_path)
        if not files:
            return f"Folder is empty Sir!"

        result = f"Found {len(files)} files Sir! "
        for f in files[:10]:
            result += f"{f}. "
        return result

    except Exception as e:
        return f"List files error Sir! {str(e)}"

def get_disk_space():
    try:
        import psutil
        drives = []
        for partition in psutil.disk_partitions():
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                total = round(usage.total / (1024**3), 1)
                used = round(usage.used / (1024**3), 1)
                free = round(usage.free / (1024**3), 1)
                drives.append(f"{partition.mountpoint} Total:{total}GB Used:{used}GB Free:{free}GB")
            except:
                pass

        if drives:
            return "Disk space Sir! " + " | ".join(drives)
        return "Could not get disk space Sir!"

    except Exception as e:
        return f"Disk space error Sir! {str(e)}"

def clean_temp_files():
    try:
        temp_path = os.environ.get('TEMP', 'C:/Windows/Temp')
        count = 0
        for file in os.listdir(temp_path):
            try:
                file_path = os.path.join(temp_path, file)
                if os.path.isfile(file_path):
                    os.unlink(file_path)
                    count += 1
                elif os.path.isdir(file_path):
                    shutil.rmtree(file_path)
                    count += 1
            except:
                pass

        return f"Cleaned {count} temporary files Sir!"

    except Exception as e:
        return f"Cleanup error Sir! {str(e)}"

def open_file(file_path):
    try:
        os.startfile(file_path)
        return f"Opening {file_path} Sir!"
    except Exception as e:
        return f"File open error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing File Manager...")
    print(get_disk_space())