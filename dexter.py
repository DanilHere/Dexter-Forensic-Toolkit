#!/usr/bin/env python3

# Name : Dexter Forensik kit
# Type : Forensik kit with interfaces made by python, small, fast and easy running with sleuth-kit
# Dependency : Sleuth kit and python
# Version : 1.2

# IMPORT LIBRARY
import os
import re
import subprocess
#os.system("clear")



# ASCII TEKS "DEXTER"

print("\033[0;97m▄\033[0;37m▄\033[0;91m▄▄▄▄▄▄\033[0;31m▄▄▄▄▄▄▄\033[0;37m       ▄\033[0;91m▄▄▄▄\033[0;31m▄▄▄▄▄▄▄▄▄\033[0;37m \033[0;97m▄\033[0;37m▄\033[0;91m▄▄▄▄▄▄\033[0;37m  \033[0;97m▄\033[0;37m▄\033[0;91m▄▄▄\033[0;31m▄▄▄\033[0;37m \033[0;97m▄\033[0;37m▄\033[0;91m▄▄▄▄\033[0;31m▄▄▄▄▄▄▄▄▄▄▄▄▄▄\033[0;37m    ▄\033[0;91m▄▄▄▄\033[0;31m▄▄▄▄▄▄▄▄▄\033[0;37m \033[0;97m▄\033[0;37m▄\033[0;91m▄▄▄▄▄▄▄\033[0;31m▄▄▄▄▄▄\033[0;37m   \033[0m")
print("\033[0;91;47m▄\033[0;37m              \033[0;31m▀▄\033[0;37m   ▄\033[0;97m▀\033[0;37m        \033[0;31m░\033[0;37m \033[0;31m░▒▓\033[0;90;41m░\033[0;37m \033[0;91;47m▄\033[0;37m      \033[0;91;41m▓\033[0;37m  \033[0;91;47m▄\033[0;37m      \033[0;31m█\033[0;37m \033[0;91;47m▄\033[0;37m             \033[0;31m░\033[0;37m \033[0;31m░▒▓\033[0;90;41m░\033[0;37m  ▄\033[0;97m▀\033[0;37m        \033[0;31m░\033[0;37m \033[0;31m░▒▓\033[0;90;41m░\033[0;37m \033[0;91;47m▄\033[0;37m              \033[0;31m▀▄\033[0;37m \033[0m")
print("\033[0;91m█\033[0;37m               \033[0;31m▐▌\033[0;37m \033[0;91m▐▌\033[0;37m            \033[0;31m░▒\033[0;90;41m▒\033[0;37m \033[0;91m█\033[0;37m      \033[0;91;41m▒\033[0;37m  \033[0;91;41m▒\033[0;37m     \033[0;31m▒\033[0;90;41m░\033[0;37m \033[0;91;41m▒\033[0;37m                \033[0;31m░▒\033[0;90;41m▒\033[0;37m \033[0;91m▐▌\033[0;37m            \033[0;31m░▒\033[0;90;41m▒\033[0;37m \033[0;91m█\033[0;37m               \033[0;31m▐▌\033[0m")
print("\033[0;91;41m▓\033[0;37m      \033[0;91;41m▒\033[0;91m▀▀\033[0;90;41m░\033[0;37m     \033[0;31m░█\033[0;37m \033[0;91;41m█\033[0;37m              \033[0;31m░\033[0;90;41m▓\033[0;37m \033[0;91;41m▓\033[0;37m      \033[0;91;41m░\033[0;37m  \033[0;91;41m░\033[0;37m     \033[0;31m░\033[0;90;41m▒\033[0;37m \033[0;91;41m░\033[0;37m                 \033[0;31m░\033[0;90;41m▓\033[0;37m \033[0;91;41m█\033[0;37m              \033[0;31m░\033[0;90;41m▓\033[0;37m \033[0;91;41m▓\033[0;37m      \033[0;91;41m▒\033[0;91m▀▀\033[0;90;41m░\033[0;37m     \033[0;31m░█\033[0m")
print("\033[0;91;41m▒\033[0;37m      \033[0;91;41m░\033[0;37m  \033[0;90;41m▒\033[0;37m      \033[0;31m█\033[0;37m \033[0;91;41m▓\033[0;37m       \033[0;31m▄▄▄▄▄▄▄\033[0;90m▄\033[0;90;41m█\033[0;37m \033[0;31m▐▌\033[0;37m     \033[0;31m█\033[0;37m  \033[0;31m█\033[0;37m     \033[0;90m▐▌\033[0;37m \033[0;31m█▄▄▄▄▄▄\033[0;37m       \033[0;31m▄▄▄▄\033[0;90m▄\033[0;90;41m█\033[0;37m \033[0;91;41m▓\033[0;37m       \033[0;31m▄▄▄▄▄▄▄\033[0;90m▄\033[0;90;41m█\033[0;37m \033[0;91;41m▒\033[0;37m      \033[0;91;41m░\033[0;37m  \033[0;90;41m▒\033[0;37m     \033[0;31m▐▌\033[0m")
print("\033[0;91;41m░\033[0;37m      \033[0;31m█\033[0;37m  \033[0;31m█▄\033[0;37m     \033[0;31m█\033[0;37m \033[0;91;41m░\033[0;37m       \033[0;91m▓▄▄▄\033[0;90m▄\033[0;37m \033[0;31m·\033[0;37m    \033[0;31m▀▄\033[0;37m    \033[0;31m█▄▄█\033[0;37m    \033[0;90m▄▀\033[0;37m        \033[0;31m█┼\033[0;37m      \033[0;31m█\033[0;37m      \033[0;91;41m░\033[0;37m       \033[0;91m▓▄▄▄\033[0;90m▄\033[0;37m \033[0;31m·\033[0;37m   \033[0;91;41m░\033[0;37m      \033[0;31m▀▀\033[0;90m▀▀\033[0;37m    \033[0;31m▄▀\033[0;37m \033[0m")
print("\033[0;31m█┼┼\033[0;37m    \033[0;31m█\033[0;37m   \033[0;90;41m░\033[0;37m    \033[0;31m┼\033[0;90;41m░\033[0;37m \033[0;31m█\033[0;37m \033[0;31m┼\033[0;37m     \033[0;90m▄▄▄▄\033[0;90;41m▒\033[0;37m   \033[0;31m·\033[0;37m    \033[0;31m█\033[0;37m          \033[0;90m▒\033[0;37m      \033[0;31m░\033[0;37m   \033[0;31m█┼┼\033[0;37m     \033[0;31m█\033[0;37m \033[0;31m·\033[0;37m \033[0;31m·\033[0;37m  \033[0;31m█\033[0;37m \033[0;31m┼\033[0;37m     \033[0;90m▄▄▄▄\033[0;90;41m▒\033[0;37m   \033[0;31m·\033[0;37m \033[0;31m█┼\033[0;37m     \033[0;31m█▀▀▀▄\033[0;37m   \033[0;31m▀▄\033[0;37m \033[0m")
print("\033[0;31m█┼\033[0;91m┼\033[0;31m┼┼\033[0;37m \033[0;31m┼█\033[0;37m   \033[0;90;41m▒\033[0;37m  \033[0;31m┼┼\033[0;91m┼\033[0;90;41m▒\033[0;37m \033[0;31m█┼\033[0;91m┼\033[0;31m┼\033[0;37m   \033[0;31m┼\033[0;91m▓\033[0;31m▄▄▄▄▄▄▄▄\033[0;37m  \033[0;31m▄▀\033[0;37m   \033[0;31m┼█▀▀█┼\033[0;37m   \033[0;90m▀▄\033[0;37m   \033[0;31m░▒░·\033[0;37m \033[0;31m█┼\033[0;91m┼\033[0;37m    \033[0;91m┼\033[0;31m█\033[0;37m   \033[0;31m░\033[0;37m  \033[0;31m█┼\033[0;91m┼\033[0;31m┼\033[0;37m   \033[0;31m┼\033[0;91m▓\033[0;31m▄▄▄▄▄▄▄▄\033[0;37m \033[0;31m█┼┼\033[0;37m   \033[0;31m┼\033[0;91;41m░\033[0;37m   \033[0;31m█\033[0;37m    \033[0;31m▐▌\033[0m")
print("\033[0;31m█┼\033[0;91m┼┼┼\033[0;31m┼\033[0;91m┼\033[0;31m█\033[0;37m   \033[0;90;41m▓\033[0;31m┼┼\033[0;91m┼\033[0;37m┼\033[0;91m┼\033[0;90;41m▓\033[0;37m \033[0;31m█┼\033[0;91m┼┼\033[0;37m \033[0;91m┼┼┼\033[0;31m┼┼\033[0;91m┼┼┼┼┼┼\033[0;90;41m░\033[0;37m \033[0;31m▐▌\033[0;91m┼\033[0;37m  \033[0;31m┼\033[0;91m┼\033[0;90;41m░\033[0;37m  \033[0;31m█\033[0;91m┼\033[0;37m    \033[0;90m▐▌\033[0;37m \033[0;31m░▒▓▒░\033[0;37m \033[0;31m█┼\033[0;91m┼┼\033[0;37m \033[0;91m┼┼\033[0;31m┼\033[0;90;41m░\033[0;37m \033[0;31m·░░░\033[0;37m \033[0;31m█┼\033[0;91m┼┼\033[0;37m \033[0;91m┼┼┼\033[0;31m┼┼\033[0;91m┼┼┼┼┼┼\033[0;90;41m░\033[0;37m \033[0;31m█┼\033[0;91m┼\033[0;31m┼┼┼\033[0;91m┼\033[0;90;41m░\033[0;37m   \033[0;90;41m░\033[0;37m   \033[0;31m┼\033[0;91m┼\033[0;90;41m░\033[0m")
print("\033[0;31m█┼\033[0;91m┼\033[0;97m┼┼\033[0;91m┼\033[0;31m┼█▄\033[0;90m▄▄▀\033[0;97m┼\033[0;91m┼\033[0;37m┼\033[0;97m┼\033[0;90m▐▌\033[0;37m \033[0;31m▐▌┼\033[0;91m┼┼\033[0;97m┼┼\033[0;91m┼┼┼\033[0;31m┼\033[0;91m┼\033[0;97m┼\033[0;91m┼┼\033[0;31m┼\033[0;90;41m▒\033[0;37m \033[0;31m█┼\033[0;91m┼\033[0;97m┼┼\033[0;91m┼\033[0;31m┼\033[0;90;41m▒\033[0;37m  \033[0;31m█\033[0;91m┼\033[0;97m┼\033[0;91m┼\033[0;37m \033[0;91m┼\033[0;31m┼\033[0;90;41m▒\033[0;37m  \033[0;31m░▒░\033[0;37m  \033[0;31m█┼\033[0;91m┼\033[0;97m┼┼\033[0;91m┼┼\033[0;31m┼\033[0;90;41m▒\033[0;37m \033[0;31m░▒▒░\033[0;37m \033[0;31m▐▌┼\033[0;91m┼┼\033[0;97m┼┼\033[0;91m┼┼┼\033[0;31m┼\033[0;91m┼\033[0;97m┼\033[0;91m┼┼\033[0;31m┼\033[0;90;41m▒\033[0;37m \033[0;31m█┼\033[0;91m┼\033[0;97m┼┼\033[0;91m┼\033[0;31m┼\033[0;90;41m▒\033[0;37m   \033[0;90;41m▒\033[0;31m┼\033[0;91m┼\033[0;37m \033[0;91m┼\033[0;31m┼\033[0;90;41m▒\033[0m")
print("\033[0;31m█┼┼\033[0;91m┼┼┼┼┼\033[0;31m┼\033[0;91m┼\033[0;31m┼┼\033[0;91m┼┼\033[0;37m┼\033[0;90m▄▀\033[0;37m  \033[0;31m·▀▄┼┼\033[0;91m┼┼\033[0;31m┼┼┼\033[0;91m┼┼┼┼\033[0;31m┼┼\033[0;90;41m▓\033[0;37m \033[0;31m█┼┼\033[0;91m┼┼\033[0;31m┼┼\033[0;90;41m▓\033[0;37m  \033[0;31m█┼\033[0;91m┼┼┼\033[0;31m┼┼\033[0;90;41m▓\033[0;37m   \033[0;31m░\033[0;37m \033[0;31m·\033[0;37m \033[0;31m█┼┼\033[0;91m┼┼\033[0;31m┼┼┼\033[0;90;41m▓\033[0;37m \033[0;31m░░░\033[0;37m  \033[0;31m·▀▄┼┼\033[0;91m┼┼\033[0;31m┼┼┼\033[0;91m┼┼┼┼\033[0;31m┼┼\033[0;90;41m▓\033[0;37m \033[0;31m█┼┼\033[0;91m┼┼\033[0;31m┼┼\033[0;90;41m▓\033[0;37m   \033[0;90;41m▓\033[0;91m┼┼┼\033[0;31m┼┼\033[0;90;41m▓\033[0m")
print("\033[0;31m▀▀▀▀▀▀▀▀▀▀▀▀▀\033[0;90m▀▀\033[0;37m       \033[0;31m▀▀▀▀▀▀▀▀▀▀▀▀\033[0;90m▀▀\033[0;37m \033[0;31m▀▀▀▀▀▀\033[0;90m▀▀\033[0;37m  \033[0;31m▀▀▀▀▀▀\033[0;90m▀▀\033[0;37m  \033[0;31m·\033[0;37m    \033[0;31m▀▀▀▀▀▀▀\033[0;90m▀▀\033[0;37m  \033[0;31m░\033[0;37m \033[0;31m·\033[0;37m    \033[0;31m▀▀▀▀▀▀▀▀▀▀▀▀\033[0;90m▀▀\033[0;37m \033[0;31m▀▀\033[0;90m▀▀▀▀▀▀\033[0;37m   \033[0;90m▀▀▀▀▀▀▀\033[0m")


print("\n" +  "\033[37m=========================================== FORENSIK TOOL KIT ================================================\033[0m")
print("\n" + "github : https://github.com/DanilHere/Dexter-Forensic-Toolkit")
print("website : https://danilhere.github.io/Dexter-Forensic-Toolkit/")

# HELPERS
import hashlib
import mmap
import datetime
import html
import shlex
import shutil

LOG_FILE = "dexter_log.txt"


def log_action(text):
    """Append every action to a log file (simple audit trail for the investigation)."""
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{datetime.datetime.now().isoformat(timespec='seconds')}] {text}\n")
    except OSError:
        pass


def run_tool(cmd, output_file=None):
    """Run a command WITHOUT a shell (no command injection). Returns True on success."""
    if output_file:
        out_abs = os.path.realpath(output_file)
        for arg in cmd:
            if os.path.isfile(arg) and os.path.realpath(arg) == out_abs:
                print(f"\033[31m[!] Output file must be different from input file: {arg}\033[0m")
                return False
    log_action("RUN: " + " ".join(cmd) + (f" > {output_file}" if output_file else ""))
    try:
        if output_file:
            with open(output_file, "wb") as f:
                result = subprocess.run(cmd, stdout=f)
        else:
            result = subprocess.run(cmd)
    except FileNotFoundError:
        print(f"\033[31m[!] '{cmd[0]}' not found. Please install it first (e.g. sudo apt install sleuthkit binwalk exiftool)\033[0m")
        return False
    except OSError as e:
        print(f"\033[31m[!] Failed to run {cmd[0]}: {e}\033[0m")
        return False

    if result.returncode != 0:
        print(f"\033[31m[!] {cmd[0]} exited with code {result.returncode}\033[0m")
        return False
    return True


def list_files():
    print("\033[36m=\033[0m" * 70)
    print("Files in this directory")
    print(os.getcwd())
    for name in sorted(os.listdir(".")):
        print(name)
    print("\033[36m=\033[0m" * 70)


def ask_file():
    path = input("\n[+] Disk image / evidence file name: ").strip()

    if not path:
        print("\033[31m[!] Path is empty!\033[0m")
        return None

    if not os.path.exists(path):
        print("\033[31m[!] File not found!\033[0m")
        return None

    if os.path.isdir(path):
        print("\033[31m[!] That is a directory, not a file / disk image file!\033[0m")
        return None

    if not os.path.isfile(path):
        print(
            "\033[31m[!] Use a disk image/copy file, "
            "do not analyze a raw device directly!\033[0m"
        )
        return None

    return path

def ask_offset():
    offset = input("\n[+] Offset point (example '2048', empty = 0): ").strip() or "0"
    if not re.fullmatch(r"[0-9]+", offset):
        print("\033[31m[!] Offset must be a number!\033[0m")
        return None
    return offset


def ask_inode(prompt="[+] inumber please : "):
    inum = input(prompt).strip()
    # inode can look like "123" or "123-128-1" (NTFS)
    if not re.fullmatch(r"[0-9]+(-[0-9]+)*", inum):
        print("\033[31m[!] Invalid inode number!\033[0m")
        return None
    return inum


def ask_int(prompt, default):
    value = input(f"{prompt} (empty = {default}): ").strip()
    if not value:
        return default
    if not re.fullmatch(r"[0-9]+", value):
        print("\033[31m[!] Must be a number!\033[0m")
        return None
    return int(value)


def ask_yes_no(prompt):
    while True:
        answer = input(prompt + " (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please type y or n.")


def pick_disk_offset():
    """Common flow: list files, ask image + offset. Returns (disk, offset) or None."""
    list_files()
    disk = ask_file()
    if not disk:
        return None
    offset = ask_offset()
    if offset is None:
        return None
    return disk, offset


def divider(color="33"):
    print(f"\033[{color}m=\033[0m" * 70)


# DISK FORENSIC MENU
def menu_disk():
    while True:
        print("\n====================")
        print("    DISK FORENSIC    ")
        print("====================")
        print("1.  MMLS      (partition layout & partition table)")
        print("2.  FLS       (list files and directories in a disk image)")
        print("3.  ICAT      (extract file content by inode number)")
        print("4.  FSSTAT    (file system details: type, size, label, etc.)")
        print("5.  ISTAT     (inode metadata: timestamps, size, blocks)")
        print("6.  FFIND     (find file name from inode number)")
        print("7.  IFIND     (find inode number from file path)")
        print("8.  DELETED   (list deleted files recursively)")
        print("9.  RECOVER   (recover files with tsk_recover)")
        print("10. TIMELINE  (MAC timeline with fls + mactime)")
        print("11. IMG_STAT  (disk image info)")
        print("12. JLS       (ext3/ext4 journal entries)")
        print("13. BLKLS     (extract unallocated space to a file)")
        print("14. Go Back")

        choice = input("\n\033[32mUSER > \033[0m").strip()

        # 1 - MMLS
        if choice == "1":
            list_files()
            disk = ask_file()
            if not disk:
                continue
            divider()
            run_tool(["mmls", disk])
            divider()

        # 2 - FLS
        elif choice == "2":
            print("FLS")
            res = pick_disk_offset()
            if not res:
                continue
            disk, offset = res

            run_tool(["fls", "-o", offset, disk])

            # Keep exploring sub directories until the user says no
            while ask_yes_no("\n[?] Do you want to explore a subdirectory?"):
                inum = ask_inode()
                if inum is None:
                    continue
                run_tool(["fls", "-o", offset, disk, inum])

        # 3 - ICAT
        elif choice == "3":
            print("ICAT")
            res = pick_disk_offset()
            if not res:
                continue
            disk, offset = res
            inum = ask_inode("\n[?] Inum Number : ")
            if inum is None:
                continue

            out = input("\nSave output to file (empty = print to terminal): ").strip()
            if run_tool(["icat", "-o", offset, disk, inum], output_file=out or None) and out:
                print(f"\033[32m[+] Saved to {out}\033[0m")

        # 4 - FSSTAT
        elif choice == "4":
            res = pick_disk_offset()
            if not res:
                continue
            disk, offset = res
            divider()
            run_tool(["fsstat", "-o", offset, disk])
            divider()

        # 5 - ISTAT
        elif choice == "5":
            res = pick_disk_offset()
            if not res:
                continue
            disk, offset = res
            inum = ask_inode("\nInum Number : ")
            if inum is None:
                continue
            divider()
            run_tool(["istat", "-o", offset, disk, inum])
            divider()

        # 6 - FFIND (inode -> name)
        elif choice == "6":
            res = pick_disk_offset()
            if not res:
                continue
            disk, offset = res
            inum = ask_inode("\nInum Number : ")
            if inum is None:
                continue
            divider()
            run_tool(["ffind", "-o", offset, disk, inum])
            divider()

        # 7 - IFIND (path -> inode)
        elif choice == "7":
            res = pick_disk_offset()
            if not res:
                continue
            disk, offset = res
            path = input("\nFile path inside the image (example /Users/test/a.txt): ").strip()
            if not path:
                print("\033[31m[!] Path is empty!\033[0m")
                continue
            divider()
            run_tool(["ifind", "-o", offset, "-n", path, disk])
            divider()

        # 8 - DELETED FILES
        elif choice == "8":
            res = pick_disk_offset()
            if not res:
                continue
            disk, offset = res
            out = input("\nSave output to file (empty = print to terminal): ").strip()
            # -r recursive, -d deleted only, -p full path
            if run_tool(["fls", "-r", "-d", "-p", "-o", offset, disk], output_file=out or None) and out:
                print(f"\033[32m[+] Saved to {out}\033[0m")

        # 9 - RECOVER
        elif choice == "9":
            res = pick_disk_offset()
            if not res:
                continue
            disk, offset = res
            outdir = input("\nOutput directory (empty = recovered_files): ").strip() or "recovered_files"
            if os.path.exists(outdir) and not os.path.isdir(outdir):
                print("\033[31m[!] That path is a file, not a directory!\033[0m")
                continue
            os.makedirs(outdir, exist_ok=True)
            cmd = ["tsk_recover", "-o", offset]
            if ask_yes_no("Recover ALL files (not only deleted/unallocated)?"):
                cmd += ["-e"]
            if run_tool(cmd + [disk, outdir]):
                print(f"\033[32m[+] Check folder: {outdir}\033[0m")

        # 10 - TIMELINE
        elif choice == "10":
            res = pick_disk_offset()
            if not res:
                continue
            disk, offset = res
            body = "body.txt"
            csv_out = input("\nTimeline output file (empty = timeline.csv): ").strip() or "timeline.csv"
            print("[*] Step 1/2: creating bodyfile with fls...")
            if not run_tool(["fls", "-r", "-m", "/", "-o", offset, disk], output_file=body):
                continue
            date_range = input("Date range (example 2024-01-01..2024-02-01, empty = all): ").strip()
            cmd = ["mactime", "-b", body, "-d", "-z", "UTC"]
            if date_range:
                if not re.fullmatch(r"[0-9-]+(\.\.[0-9-]+)?", date_range):
                    print("\033[31m[!] Invalid date range!\033[0m")
                    continue
                cmd.append(date_range)
            print("[*] Step 2/2: creating timeline with mactime (UTC)...")
            if run_tool(cmd, output_file=csv_out):
                print(f"\033[32m[+] Timeline saved to {csv_out} (bodyfile: {body})\033[0m")

        # 11 - IMG_STAT
        elif choice == "11":
            list_files()
            disk = ask_file()
            if not disk:
                continue
            divider()
            run_tool(["img_stat", disk])
            divider()

        # 12 - JLS
        elif choice == "12":
            res = pick_disk_offset()
            if not res:
                continue
            disk, offset = res
            divider()
            run_tool(["jls", "-o", offset, disk])
            divider()

        # 13 - BLKLS (unallocated space)
        elif choice == "13":
            res = pick_disk_offset()
            if not res:
                continue
            disk, offset = res
            out = input("\nOutput file (empty = unallocated.bin): ").strip() or "unallocated.bin"
            if run_tool(["blkls", "-o", offset, disk], output_file=out):
                print(f"\033[32m[+] Unallocated space saved to {out}\033[0m")
                print("    Tip: run File Analysis > File carving on this file to find deleted files.")

        # 14 - BACK
        elif choice == "14":
            break

        else:
            print("Not Valid!")


# BINWALK MENU
def menu_binwalk():
    while True:
        print("\n====================")
        print("      BINWALK       ")
        print("====================")
        print("1. Scan file (find embedded files / signatures)")
        print("2. Extract embedded files")
        print("3. Go Back")

        choice = input("\n\033[32mUSER > \033[0m").strip()

        if choice == "1":
            list_files()
            target = ask_file()
            if not target:
                continue
            divider()
            run_tool(["binwalk", target])
            divider()

        elif choice == "2":
            list_files()
            target = ask_file()
            if not target:
                continue
            outdir = input("\nOutput directory (empty = binwalk_out): ").strip() or "binwalk_out"
            if os.path.exists(outdir) and not os.path.isdir(outdir):
                print("\033[31m[!] That path is a file, not a directory!\033[0m")
                continue
            os.makedirs(outdir, exist_ok=True)
            if run_tool(["binwalk", "-e", "-C", outdir, target]):
                print(f"\033[32m[+] Check folder: {outdir}\033[0m")

        elif choice == "3":
            break

        else:
            print("Not Valid!")


# FILE ANALYSIS (pure python, no extra dependency)
MAGIC = [
    (b"\xff\xd8\xff", 0, "JPEG image", (".jpg", ".jpeg")),
    (b"\x89PNG\r\n\x1a\n", 0, "PNG image", (".png",)),
    (b"GIF87a", 0, "GIF image", (".gif",)),
    (b"GIF89a", 0, "GIF image", (".gif",)),
    (b"BM", 0, "BMP image", (".bmp",)),
    (b"%PDF", 0, "PDF document", (".pdf",)),
    (b"PK\x03\x04", 0, "ZIP / Office (docx, xlsx, apk, jar)", (".zip", ".docx", ".xlsx", ".pptx", ".apk", ".jar")),
    (b"Rar!\x1a\x07", 0, "RAR archive", (".rar",)),
    (b"7z\xbc\xaf\x27\x1c", 0, "7-Zip archive", (".7z",)),
    (b"\x1f\x8b", 0, "GZIP archive", (".gz", ".tgz")),
    (b"\x7fELF", 0, "ELF executable", ("", ".elf", ".so", ".bin")),
    (b"MZ", 0, "Windows executable (PE)", (".exe", ".dll", ".sys")),
    (b"SQLite format 3\x00", 0, "SQLite database", (".db", ".sqlite", ".sqlite3")),
    (b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1", 0, "OLE2 (old Office doc)", (".doc", ".xls", ".ppt", ".msi")),
    (b"ID3", 0, "MP3 audio", (".mp3",)),
    (b"ftyp", 4, "MP4 / MOV video", (".mp4", ".mov", ".m4a")),
    (b"RIFF", 0, "RIFF container (WAV/AVI/WEBP)", (".wav", ".avi", ".webp")),
]


def detect_type(path):
    with open(path, "rb") as f:
        head = f.read(32)
    for sig, off, name, exts in MAGIC:
        if head[off:off + len(sig)] == sig:
            return name, exts
    return None, ()


def file_type_check():
    list_files()
    path = ask_file()
    if not path:
        return
    try:
        name, exts = detect_type(path)
        size = os.path.getsize(path)
    except OSError as e:
        print(f"\033[31m[!] Cannot read file: {e}\033[0m")
        return
    ext = os.path.splitext(path)[1].lower()
    divider()
    print(f"File       : {path}")
    print(f"Size       : {size} bytes")
    print(f"Detected   : {name or 'Unknown (no matching signature)'}")
    print(f"Extension  : {ext or '(none)'}")
    if name and ext not in exts:
        print("\033[31m[!] Extension does NOT match the real file type (possible renamed/disguised file)\033[0m")
    divider()


def hash_file():
    list_files()
    path = ask_file()
    if not path:
        return
    md5, sha1, sha256 = hashlib.md5(), hashlib.sha1(), hashlib.sha256()
    try:
        with open(path, "rb") as f:
            while chunk := f.read(1024 * 1024):
                md5.update(chunk)
                sha1.update(chunk)
                sha256.update(chunk)
    except OSError as e:
        print(f"\033[31m[!] Cannot read file: {e}\033[0m")
        return
    results = {"MD5": md5.hexdigest(), "SHA1": sha1.hexdigest(), "SHA256": sha256.hexdigest()}
    divider()
    for k, v in results.items():
        print(f"{k:7}: {v}")
    divider()
    log_action(f"HASH {path} SHA256={results['SHA256']}")

    expected = input("Compare with a known hash (empty = skip): ").strip().lower()
    if expected:
        if expected in results.values():
            print("\033[32m[+] MATCH - file is identical to the reference hash\033[0m")
        else:
            print("\033[31m[!] NO MATCH - file differs from the reference hash\033[0m")


def extract_strings():
    list_files()
    path = ask_file()
    if not path:
        return
    min_len = ask_int("\nMinimum string length", 6)
    if min_len is None or min_len < 1:
        return
    keyword = input("Filter keyword (case-insensitive, empty = no filter): ").strip().lower().encode()
    out = input("Save output to file (empty = print to terminal): ").strip()

    pattern = re.compile(rb"[\x20-\x7e]{%d,}" % min_len)
    if out and os.path.realpath(out) == os.path.realpath(path):
        print("\033[31m[!] Output file cannot be the same as the input file!\033[0m")
        return
    fout = None
    count = 0
    try:
        if out:
            fout = open(out, "w", encoding="utf-8")
        with open(path, "rb") as f:
            carry = b""
            carry_start = 0
            file_pos = 0  # file offset of the next chunk
            while True:
                chunk = f.read(4 * 1024 * 1024)
                chunk_start = file_pos
                if chunk:
                    file_pos += len(chunk)
                if carry:
                    data = carry + chunk
                    data_start = carry_start
                else:
                    data = chunk
                    data_start = chunk_start
                carry = b""
                matches = list(pattern.finditer(data))
                # a string touching the end of the buffer may continue in the next chunk
                if chunk and matches and matches[-1].end() == len(data):
                    last = matches.pop()
                    carry = last.group()
                    carry_start = data_start + last.start()
                for m in matches:
                    s = m.group()
                    if keyword and keyword not in s.lower():
                        continue
                    line = f"{data_start + m.start():>12}: {s.decode('ascii')}"
                    count += 1
                    if fout:
                        fout.write(line + "\n")
                    else:
                        print(line)
                if not chunk:
                    break
    except OSError as e:
        print(f"\033[31m[!] Error: {e}\033[0m")
        return
    except KeyboardInterrupt:
        print("\n[!] Interrupted")
        return
    finally:
        if fout:
            fout.close()
    print(f"\033[32m[+] {count} strings found" + (f", saved to {out}" if out else "") + "\033[0m")


def hexdump():
    list_files()
    path = ask_file()
    if not path:
        return
    start = ask_int("\nStart offset (bytes)", 0)
    if start is None:
        return
    length = ask_int("Length (bytes)", 256)
    if length is None:
        return
    length = min(length, 65536)
    try:
        with open(path, "rb") as f:
            f.seek(start)
            data = f.read(length)
    except OSError as e:
        print(f"\033[31m[!] Cannot read file: {e}\033[0m")
        return
    divider()
    for i in range(0, len(data), 16):
        row = data[i:i + 16]
        hexpart = " ".join(f"{b:02x}" for b in row).ljust(47)
        asc = "".join(chr(b) if 32 <= b < 127 else "." for b in row)
        print(f"{start + i:08x}  {hexpart}  |{asc}|")
    divider()


def show_exif():
    list_files()
    path = ask_file()
    if not path:
        return
    divider()
    run_tool(["exiftool", path])
    divider()


# (name, header, footer or None, max size, footer extra bytes)
CARVE_TYPES = [
    ("jpg", b"\xff\xd8\xff", b"\xff\xd9", 20 * 1024 * 1024, 0),
    ("png", b"\x89PNG\r\n\x1a\n", b"IEND\xaeB`\x82", 20 * 1024 * 1024, 0),
    ("pdf", b"%PDF-", b"%%EOF", 50 * 1024 * 1024, 0),
    ("gif", b"GIF8", b"\x00\x3b", 20 * 1024 * 1024, 0),
    ("zip", b"PK\x03\x04", b"PK\x05\x06", 100 * 1024 * 1024, 18),
]


def carve_files():
    """Simple header/footer signature carving (works on raw images, unallocated dumps, etc.)."""
    list_files()
    path = ask_file()
    if not path:
        return
    outdir = input("\nOutput directory (empty = carved): ").strip() or "carved"
    if os.path.exists(outdir) and not os.path.isdir(outdir):
        print("\033[31m[!] That path is a file, not a directory!\033[0m")
        return
    os.makedirs(outdir, exist_ok=True)

    total = 0
    try:
        with open(path, "rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as mm:
            for ext, header, footer, max_size, extra in CARVE_TYPES:
                pos = mm.find(header)
                found = 0
                while pos != -1 and found < 1000:
                    end = mm.find(footer, pos + len(header), min(pos + max_size, len(mm)))
                    if end != -1:
                        end += len(footer) + extra
                        name = os.path.join(outdir, f"{ext}_{pos:010d}.{ext}")
                        with open(name, "wb") as out:
                            out.write(mm[pos:end])
                        found += 1
                        pos = mm.find(header, end)
                    else:
                        pos = mm.find(header, pos + 1)
                print(f"[*] {ext.upper():4}: {found} file(s) carved")
                total += found
    except ValueError:
        print("\033[31m[!] File is empty!\033[0m")
        return
    except OSError as e:
        print(f"\033[31m[!] Error: {e}\033[0m")
        return
    log_action(f"CARVE {path} -> {outdir} ({total} files)")
    print(f"\033[32m[+] Total {total} files saved in {outdir}\033[0m")


def menu_file_analysis():
    while True:
        print("\n====================")
        print("    FILE ANALYSIS    ")
        print("====================")
        print("1. Hash file (MD5 / SHA1 / SHA256) + compare")
        print("2. File type check (magic bytes, detect fake extension)")
        print("3. Strings (extract readable text, with keyword filter)")
        print("4. Hex viewer")
        print("5. Metadata (EXIF) with exiftool")
        print("6. File carving (JPG, PNG, PDF, GIF, ZIP)")
        print("7. Hash set lookup (hfind, e.g. NSRL known files)")
        print("8. Go Back")

        choice = input("\n\033[32mUSER > \033[0m").strip()

        if choice == "1":
            hash_file()
        elif choice == "2":
            file_type_check()
        elif choice == "3":
            extract_strings()
        elif choice == "4":
            hexdump()
        elif choice == "5":
            show_exif()
        elif choice == "6":
            carve_files()
        elif choice == "7":
            hashset_lookup()
        elif choice == "8":
            break
        else:
            print("Not Valid!")


# HASH SET LOOKUP (hfind)
def compute_hashes(path):
    hs = {"MD5": hashlib.md5(), "SHA1": hashlib.sha1(), "SHA256": hashlib.sha256()}
    with open(path, "rb") as f:
        while chunk := f.read(1024 * 1024):
            for h in hs.values():
                h.update(chunk)
    return {k: v.hexdigest() for k, v in hs.items()}


def hashset_lookup():
    while True:
        print("\n--- HASH SET LOOKUP (hfind) ---")
        print("Checks whether a hash is in a known-file database (NSRL, custom hash list).")
        print("1. Create index for a hash database (needed once per database)")
        print("2. Look up a hash value")
        print("3. Look up the hash of a file")
        print("4. Back")
        choice = input("\n\033[32mUSER > \033[0m").strip()

        if choice == "1":
            list_files()
            db = ask_file()
            if not db:
                continue
            dbtype = input("Database type (nsrl-md5, nsrl-sha1, md5sum, encase, hk): ").strip().lower()
            if dbtype not in ("nsrl-md5", "nsrl-sha1", "md5sum", "encase", "hk"):
                print("\033[31m[!] Unknown database type!\033[0m")
                continue
            run_tool(["hfind", "-i", dbtype, db])

        elif choice == "2":
            list_files()
            db = ask_file()
            if not db:
                continue
            value = input("Hash (MD5 or SHA1): ").strip()
            if not re.fullmatch(r"[0-9a-fA-F]{32}|[0-9a-fA-F]{40}", value):
                print("\033[31m[!] Not a valid MD5/SHA1 hash!\033[0m")
                continue
            divider()
            run_tool(["hfind", db, value])
            divider()

        elif choice == "3":
            list_files()
            db = ask_file()
            if not db:
                continue
            target = ask_file()
            if not target:
                continue
            algo = input("Hash type used by the database (md5/sha1, empty = md5): ").strip().upper() or "MD5"
            if algo not in ("MD5", "SHA1"):
                print("\033[31m[!] Choose md5 or sha1!\033[0m")
                continue
            try:
                value = compute_hashes(target)[algo]
            except OSError as e:
                print(f"\033[31m[!] Cannot read file: {e}\033[0m")
                continue
            print(f"{algo}: {value}")
            divider()
            run_tool(["hfind", db, value])
            divider()

        elif choice == "4":
            break
        else:
            print("Not Valid!")


# MEMORY FORENSIC (Volatility 3)
VOL_PLUGINS = [
    ("Identify OS (banners)", "banners.Banners"),
    ("Windows: image info", "windows.info"),
    ("Windows: process list (pslist)", "windows.pslist"),
    ("Windows: process tree (pstree)", "windows.pstree"),
    ("Windows: hidden process scan (psscan)", "windows.psscan"),
    ("Windows: command lines (cmdline)", "windows.cmdline"),
    ("Windows: network connections (netscan)", "windows.netscan"),
    ("Windows: loaded DLLs (dlllist)", "windows.dlllist"),
    ("Windows: injected code hunt (malfind)", "windows.malfind"),
    ("Windows: file scan (filescan)", "windows.filescan"),
    ("Windows: registry hives (hivelist)", "windows.registry.hivelist"),
    ("Linux: process list (pslist)", "linux.pslist"),
    ("Linux: bash history", "linux.bash"),
]


def find_volatility():
    for name in ("vol", "vol3", "volatility3"):
        path = shutil.which(name)
        if path:
            return path
    return None


def menu_memory():
    vol = find_volatility()
    if not vol:
        print("\033[31m[!] Volatility 3 not found (looked for: vol, vol3, volatility3).\033[0m")
        print("    Install it with: pip install volatility3")
        return

    custom_no = len(VOL_PLUGINS) + 1
    back_no = len(VOL_PLUGINS) + 2
    while True:
        print("\n====================")
        print("   MEMORY FORENSIC   ")
        print("====================")
        for i, (label, _) in enumerate(VOL_PLUGINS, 1):
            print(f"{i}. {label}")
        print(f"{custom_no}. Custom plugin (with extra arguments)")
        print(f"{back_no}. Go Back")

        choice = input("\n\033[32mUSER > \033[0m").strip()
        if not re.fullmatch(r"[0-9]+", choice):
            print("Not Valid!")
            continue
        n = int(choice)
        if n == back_no:
            break
        if not (1 <= n <= custom_no):
            print("Not Valid!")
            continue

        list_files()
        dump = ask_file()
        if not dump:
            continue

        extra = []
        if n == custom_no:
            plugin = input("Plugin name (example windows.pslist): ").strip()
            if not re.fullmatch(r"[A-Za-z0-9_.]+", plugin):
                print("\033[31m[!] Invalid plugin name!\033[0m")
                continue
            try:
                extra = shlex.split(input("Extra arguments (example --pid 4, empty = none): "))
            except ValueError:
                print("\033[31m[!] Invalid arguments (unbalanced quotes)!\033[0m")
                continue
        else:
            plugin = VOL_PLUGINS[n - 1][1]

        out = input("Save output to file (empty = print to terminal): ").strip()
        if run_tool([vol, "-f", dump, plugin] + extra, output_file=out or None) and out:
            print(f"\033[32m[+] Saved to {out}\033[0m")


# REPORT (HTML)
def make_report():
    print("\n--- CASE REPORT ---")
    case_id = input("Case number: ").strip() or "-"
    examiner = input("Examiner name: ").strip() or "-"
    notes = input("Notes / summary (one line): ").strip()

    evidence = []
    print("Evidence files to hash (empty line to finish):")
    while True:
        p = input("  evidence file: ").strip()
        if not p:
            break
        if not os.path.isfile(p):
            print("\033[31m  [!] File not found!\033[0m")
            continue
        evidence.append(p)

    esc = html.escape
    rows = ""
    for p in evidence:
        print(f"[*] Hashing {p} ...")
        try:
            h = compute_hashes(p)
        except OSError as e:
            print(f"\033[31m[!] Cannot read {p}: {e}\033[0m")
            continue
        rows += (f"<tr><td>{esc(p)}</td><td>{os.path.getsize(p)}</td>"
                 f"<td><code>{h['MD5']}</code></td><td><code>{h['SHA1']}</code></td>"
                 f"<td><code>{h['SHA256']}</code></td></tr>\n")
    if not rows:
        rows = "<tr><td colspan='5'>No evidence files listed</td></tr>"

    try:
        with open(LOG_FILE, encoding="utf-8") as f:
            log_lines = [line.rstrip("\n") for line in f]
    except OSError:
        log_lines = []
    log_html = "\n".join(esc(line) for line in log_lines) or "(no actions logged)"

    now = datetime.datetime.now()
    css = ("body{font-family:Arial,sans-serif;max-width:1000px;margin:30px auto;padding:0 16px;color:#222}"
           "h1{border-bottom:3px solid #b00020;padding-bottom:6px}"
           "table{border-collapse:collapse;width:100%;margin:10px 0}"
           "td,th{border:1px solid #ccc;padding:6px 8px;text-align:left;font-size:13px;vertical-align:top}"
           "th{background:#f2f2f2}code{font-size:11px;word-break:break-all}"
           "pre{background:#111;color:#ddd;padding:12px;overflow-x:auto;font-size:12px}")
    page = (
        "<!DOCTYPE html><html><head><meta charset='utf-8'><title>Dexter Report</title>"
        f"<style>{css}</style></head><body>\n"
        "<h1>Dexter Forensic Report</h1>\n"
        "<table>"
        f"<tr><th>Case number</th><td>{esc(case_id)}</td></tr>"
        f"<tr><th>Examiner</th><td>{esc(examiner)}</td></tr>"
        f"<tr><th>Generated</th><td>{now.strftime('%Y-%m-%d %H:%M:%S')}</td></tr>"
        f"<tr><th>Working directory</th><td>{esc(os.getcwd())}</td></tr>"
        f"<tr><th>Notes</th><td>{esc(notes) or '-'}</td></tr>"
        "</table>\n"
        "<h2>Evidence</h2>\n"
        "<table><tr><th>File</th><th>Size (bytes)</th><th>MD5</th><th>SHA1</th><th>SHA256</th></tr>\n"
        f"{rows}</table>\n"
        "<h2>Action log</h2>\n"
        f"<pre>{log_html}</pre>\n"
        "</body></html>\n"
    )
    name = f"report_{now.strftime('%Y%m%d_%H%M%S')}.html"
    with open(name, "w", encoding="utf-8") as f:
        f.write(page)
    log_action(f"REPORT created: {name}")
    print(f"\033[32m[+] Report saved to {name}\033[0m")
    print("    Tip: open it in a browser and use Print > Save as PDF if you need a PDF.")


# MAIN MENU
def main_menu():
    while True:
        print("\n====================")
        print("    MAIN MENU    ")
        print("====================")
        print("1. List File (In this directory)")
        print("2. Disk Forensic")
        print("3. Binwalk")
        print("4. File Analysis")
        print("5. Memory Forensic (Volatility 3)")
        print("6. Create Report (HTML)")
        print("7. Quit")

        choice = input("\n\033[32mUSER > \033[0m").strip()

        if choice == "1":
            print("\n\033[31mYOUR FILE IS...\033[0m")
            list_files()

        elif choice == "2":
            menu_disk()

        elif choice == "3":
            menu_binwalk()

        elif choice == "4":
            menu_file_analysis()

        elif choice == "5":
            menu_memory()

        elif choice == "6":
            make_report()

        elif choice == "7":
            print("Goodbye......")
            break

        else:
            print("Not Valid!")


if __name__ == "__main__":
    try:
        main_menu()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye......")
