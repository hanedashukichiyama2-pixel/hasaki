import paramiko
import os
import sys

HOST = "45.119.83.233"
PORT = 22
USER = "root"
PASS = "nSmaPGEY39"
REMOTE_ROOT = "/var/www/kiotviet.test9.io.vn"
LOCAL_ROOT = r"c:\xampp\htdocs\hasaki"

EXCLUDE_FILES = {
    "deploy.py", "run.bat", "kiotviet.conf",
    "build_hot_deals.py", "debug_sidebar.py", "fix_sidebar.py",
    "fix_sidebar2.py", "fix_sidebar_final.py", "inject_cards.py",
    "inject_remaining.py", "strip_index.py", "submenus_extra.html"
}
EXCLUDE_DIRS = {"Giao diện", "__pycache__", ".git", "node_modules"}

def upload_dir(sftp, local_dir, remote_dir):
    try:
        sftp.stat(remote_dir)
    except FileNotFoundError:
        print(f"  mkdir {remote_dir}")
        sftp.mkdir(remote_dir)

    for entry in os.listdir(local_dir):
        if entry in EXCLUDE_FILES or entry in EXCLUDE_DIRS:
            continue
        local_path = os.path.join(local_dir, entry)
        remote_path = remote_dir + "/" + entry
        if os.path.isdir(local_path):
            upload_dir(sftp, local_path, remote_path)
        else:
            print(f"  upload: {local_path.replace(LOCAL_ROOT, '')} -> {remote_path}")
            sftp.put(local_path, remote_path)

def main():
    print(f"Connecting to {HOST}...")
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(HOST, port=PORT, username=USER, password=PASS, timeout=30)
    print("Connected!")

    sftp = client.open_sftp()
    print(f"\nUploading to {REMOTE_ROOT}...\n")
    upload_dir(sftp, LOCAL_ROOT, REMOTE_ROOT)

    sftp.close()
    client.close()
    print("\nDone! All files uploaded successfully.")
    print(f"Visit: http://kiotviet.test9.io.vn/")

if __name__ == "__main__":
    main()
