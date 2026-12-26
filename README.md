# Dexter Forensic Toolkit — Python Digital Forensics CLI

**English** | [Bahasa Indonesia](README.id.md)

Dexter Forensic Toolkit is an open-source, Python-based digital forensics CLI for Linux. It brings **The Sleuth Kit (TSK)**, **Binwalk**, **Volatility 3**, and **ExifTool** into one interactive terminal menu, with built-in file analysis, disk image examination, deleted-file recovery, memory forensics, hash verification, file carving, audit logging, and HTML case reporting. Use it as a lightweight digital forensics and computer forensics toolkit for authorized investigations and forensic learning.

- **Version:** 1.2.1
- **Type:** Interactive CLI (numbered menus)
- **Core dependencies:** Python 3.8+ and Sleuth Kit

---

Visit [Official Website](https://danilhere.github.io/Dexter-Forensic-Toolkit/)

---

## Features

### Disk Forensic (Sleuth Kit)

| Menu | Tool | Purpose |
|------|------|---------|
| 1 | `mmls` | Show the partition layout and partition table |
| 2 | `fls` | List files and directories in an image, with sub-directory browsing by inode |
| 3 | `icat` | Extract file content by inode number (to screen or to a file) |
| 4 | `fsstat` | File system details (type, size, label, etc.) |
| 5 | `istat` | Inode metadata (timestamps, size, blocks) |
| 6 | `ffind` | Find a file name from an inode number |
| 7 | `ifind` | Find an inode number from a file path |
| 8 | `fls -r -d -p` | List all deleted files |
| 9 | `tsk_recover` | Recover files (deleted only, or everything) |
| 10 | `fls -m` + `mactime` | MAC timeline (UTC, optional date range) |
| 11 | `img_stat` | Disk image information |
| 12 | `jls` | ext3/ext4 journal entries |
| 13 | `blkls` | Extract unallocated space to a single file |

### Binwalk

- **Scan** a file for signatures and embedded files.
- **Extract** embedded files into an output folder.

### File Analysis (pure Python)

- **Hash** MD5, SHA1, and SHA256 in one pass, with comparison against a reference hash.
- **File type check** using magic bytes, warning when the extension does not match the content.
- **Strings** (ASCII) with offsets, minimum length, and keyword filter. Read in chunks, so it is safe for large images.
- **Hex viewer** with selectable offset and length (up to 64 KB per view).
- **EXIF metadata** via `exiftool`.
- **File carving** by header/footer signatures for JPG, PNG, PDF, GIF, and ZIP.
- **Hash set lookup** via `hfind` (NSRL or your own hash list): build an index, look up a hash, or look up the hash of a file.

### Memory Forensic (Volatility 3)

Ready-made plugins: `banners`, `windows.info`, `windows.pslist`, `windows.pstree`, `windows.psscan`, `windows.cmdline`, `windows.netscan`, `windows.dlllist`, `windows.malfind`, `windows.filescan`, `windows.registry.hivelist`, `linux.pslist`, `linux.bash`. There is also a **custom plugin** option with extra arguments (for example `--pid 4`).

### Report and Log

- Every command that Dexter runs is automatically recorded in `dexter_log.txt` with a timestamp.
- The **Create Report** menu produces an HTML report containing case details, evidence hashes, and the full action log.

---

## Installation

### 1. Python

Requires Python **3.8 or newer**.

```bash
python3 --version
```

### 2. Supporting tools (Debian/Ubuntu/Kali)

```bash
sudo apt update
sudo apt install sleuthkit binwalk libimage-exiftool-perl
pip install volatility3
```

You do not need every tool installed. A feature whose tool is missing prints a `'tool_name' not found` message while the rest keeps working. **File Analysis** (except EXIF and hfind) needs no extra tools at all.

| Requirement | Used by |
|-------------|---------|
| `sleuthkit` | All Disk Forensic menus and Hash set lookup |
| `binwalk` | Binwalk menu |
| `exiftool` | EXIF metadata |
| `volatility3` | Memory Forensic menu (`vol`, `vol3`, or `volatility3` command) |

### 3. Install Dexter globally (run `dexter` from anywhere)

By default you have to run `python3 dexter.py` from the folder that contains the script. To call it with a single `dexter` command from any folder, install it once as shown below. Since Dexter reads evidence from the **current working directory**, the workflow becomes: `cd` into your case folder, then run `dexter`.

The steps below install for the **current user only** and do not need `sudo`.

#### Step 1: Make the script executable and copy it to `~/.local/bin`

Make sure the first line of `dexter.py` is the shebang `#!/usr/bin/env python3`. Then, from the folder that contains `dexter.py`:

```bash
mkdir -p ~/.local/bin
cp dexter.py ~/.local/bin/dexter
chmod +x ~/.local/bin/dexter
```

This works the same in bash, zsh, and fish. If you would rather keep a single copy of the script (so edits apply immediately), use a symlink instead of `cp`:

```bash
chmod +x dexter.py
ln -s "$PWD/dexter.py" ~/.local/bin/dexter
```

#### Step 2: Add `~/.local/bin` to your `PATH`

Pick the shell you use. If you are not sure, run `echo $SHELL`.

**Bash**

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

> On some systems (for example macOS or a login shell over SSH), bash reads `~/.bash_profile` instead of `~/.bashrc`. Use that file if the command is not found after reopening the terminal.

**Zsh**

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

**Fish**

```fish
fish_add_path $HOME/.local/bin
```

`fish_add_path` (fish 3.2 or newer) saves the change permanently, so there is no config file to edit and no reload needed. On an older fish version, use this instead:

```fish
set -U fish_user_paths $HOME/.local/bin $fish_user_paths
```

#### Step 3: Verify

Open a new terminal (or reload as shown above), then:

```bash
which dexter        # fish: type -p dexter
cd ~/cases/case01   # any folder that contains your evidence
dexter
```

`which dexter` should print `~/.local/bin/dexter`, and the Dexter main menu should open.

#### Alternative: use an alias instead of copying to `PATH`

If you prefer not to put the script in `~/.local/bin`, you can point a shell alias at it. Keep `dexter.py` in a permanent location, for example `~/tools/dexter/dexter.py`.

| Shell | Command |
|-------|---------|
| Bash | `echo "alias dexter='python3 ~/tools/dexter/dexter.py'" >> ~/.bashrc && source ~/.bashrc` |
| Zsh | `echo "alias dexter='python3 ~/tools/dexter/dexter.py'" >> ~/.zshrc && source ~/.zshrc` |
| Fish | `alias dexter 'python3 ~/tools/dexter/dexter.py'` then `funcsave dexter` |

Aliases only work in interactive shells. If you want `dexter` to be callable from scripts or other programs too, use the `~/.local/bin` method above.

#### Alternative: system-wide install (all users)

```bash
sudo install -m 755 dexter.py /usr/local/bin/dexter
```

`/usr/local/bin` is already in `PATH` on most systems, so no shell configuration is needed for bash, zsh, or fish.

#### Update and uninstall

To update, copy the new `dexter.py` over the installed one (not needed if you used a symlink):

```bash
cp dexter.py ~/.local/bin/dexter
```

To uninstall:

```bash
rm ~/.local/bin/dexter
```

Then remove the `PATH` line you added to `~/.bashrc` or `~/.zshrc` (for fish, run `set -U --erase fish_user_paths` only if you have no other custom entries, or edit the list manually with `echo $fish_user_paths`).

---

## Usage

Put `dexter.py` in the same folder as your evidence (disk images, memory dumps, etc.), then run:

```bash
python3 dexter.py
```

If you installed Dexter globally (see [Install Dexter globally](#3-install-dexter-globally-run-dexter-from-anywhere)), just `cd` to your evidence folder and run:

```bash
dexter
```

Dexter reads files from the **current working directory**, and all output is saved there too. Use **1. List File** to see what is available.

Exit at any time with **Quit** or `Ctrl+C`.

### Example workflow: investigating a disk image

1. **Inspect partitions.** Disk Forensic, choose `1 MMLS`, and note the **Start** value of the partition you want to examine (for example `2048`).
2. **Check the file system.** Choose `4 FSSTAT` and enter offset `2048`.
3. **Browse files.** Choose `2 FLS` with the same offset. To enter a sub-directory, answer `y` and enter the directory's inode.
4. **Extract important files.** Choose `3 ICAT`, enter the inode, then give an output file name.
5. **Look for deleted files.** Choose `8 DELETED`, or go straight to `9 RECOVER`.
6. **Build a timeline.** Choose `10 TIMELINE`. The result is `timeline.csv`, which opens in any spreadsheet.
7. **Carve leftovers.** Choose `13 BLKLS` to produce `unallocated.bin`, then run **File Analysis > File carving** on it.
8. **Create a report.** Main menu `6 Create Report (HTML)`.

> **About offsets:** the offset is the partition's starting position in **sectors**, as shown by `mmls`. Leave it empty (default `0`) if the image contains a single file system with no partition table.

### Example workflow: analyzing a suspicious file

1. **File Analysis > Hash file** to record the hash and compare it with a reference.
2. **File type check** to confirm the extension matches the content.
3. **Strings** with keywords such as `password`, `http`, or `.exe`.
4. **Binwalk > Scan** if you suspect embedded files.

---

## Generated Files

| File / folder | Created by |
|---------------|------------|
| `dexter_log.txt` | Every command that was run (audit log) |
| `body.txt` | Intermediate bodyfile for TIMELINE |
| `timeline.csv` | TIMELINE result (name can be changed) |
| `recovered_files/` | RECOVER (`tsk_recover`) |
| `unallocated.bin` | BLKLS |
| `binwalk_out/` | Binwalk > Extract |
| `carved/` | File carving (`jpg_<offset>.jpg`, etc.) |
| `report_YYYYMMDD_HHMMSS.html` | Create Report |

---

## Limitations

- **Carving** recognizes only 5 types (JPG, PNG, PDF, GIF, ZIP), with a maximum of 1000 files per type and a size cap per file (20 MB for images, 50 MB for PDF, 100 MB for ZIP). Fragmented files will not be recovered intact.
- **Strings** extracts ASCII text only (not UTF-16, which Windows commonly uses).
- **Hex viewer** shows at most 64 KB at a time.
- Dexter does not replace professional tools such as Autopsy or FTK. It is meant as a light, fast toolkit.
- Developed with a Linux environment in mind. Terminal colors use ANSI codes.

---

## Security and Ethics Notes

- **Work on copies.** Always analyze a copy (made with `dd`/`dcfldd`/FTK Imager) rather than the original evidence. Dexter does not write to the source image, but all extracted output is written to the working directory.
- **Record hashes before and after** analysis (Hash file menu) to show the evidence was not altered.
- All commands run **without a shell** (`subprocess` with an argument list), so user input cannot be injected as shell commands. Offset, inode, plugin name, and hash inputs are also validated.
- Use Dexter only on devices and data that you own or are legally authorized to examine.
- Carved or recovered files may contain malware. Do not open them casually; use a virtual machine or an isolated environment.

---

## Troubleshooting

| Problem | Cause and fix |
|---------|---------------|
| `'fls' not found` (or another tool) | The tool is not installed. Run the installation commands above. |
| `Cannot determine file system type` | Wrong offset. Run `MMLS` first and use the correct partition **Start** value. |
| `File not found!` | Wrong file name, or the file is not in the working directory. Check with **List File**. |
| `Offset must be a number!` | The offset must be a number (sectors), with no spaces or units. |
| `Invalid inode number!` | The inode must look like `123` or `123-128-1` (NTFS). |
| `Volatility 3 not found` | Run `pip install volatility3` and make sure `vol` is in your `PATH`. |
| Volatility plugin error | Make sure the plugin matches the dump's OS (`windows.*` for Windows, `linux.*` for Linux). |
| Binwalk extract produces nothing | No matching signature, or it needs extra extraction tools (for example `unzip`, `squashfs-tools`). |
| `dexter: command not found` | `~/.local/bin` is not in `PATH`. Redo Step 2 for your shell, then open a new terminal. Check with `echo $PATH`. |
| `Permission denied` when running `dexter` | The file is not executable. Run `chmod +x ~/.local/bin/dexter`. |
| `dexter` still runs an old version | A different copy is earlier in `PATH`. Check with `which -a dexter` (fish: `type -a dexter`). |

---

## Menu Structure

```
MAIN MENU
├── 1. List File
├── 2. Disk Forensic
│   ├── 1 MMLS      ├── 6 FFIND     ├── 11 IMG_STAT
│   ├── 2 FLS       ├── 7 IFIND     ├── 12 JLS
│   ├── 3 ICAT      ├── 8 DELETED   ├── 13 BLKLS
│   ├── 4 FSSTAT    ├── 9 RECOVER   └── 14 Go Back
│   └── 5 ISTAT     └── 10 TIMELINE
├── 3. Binwalk (scan, extract)
├── 4. File Analysis
│   ├── 1 Hash      ├── 4 Hex viewer
│   ├── 2 File type ├── 5 EXIF
│   ├── 3 Strings   ├── 6 Carving
│   └── 7 Hash set lookup (hfind)
├── 5. Memory Forensic (Volatility 3)
├── 6. Create Report (HTML)
└── 7. Quit
```

---

## Version History

| Version | Changes |
|---------|---------|
| 1.2.1 | fix bug and ambigu question |
| 1.2 | Memory Forensic (Volatility 3), HTML report, JLS, BLKLS, hash set lookup (hfind) |
| 1.1 | FSSTAT, ISTAT, FFIND, IFIND, DELETED, RECOVER, TIMELINE, IMG_STAT; Binwalk menu; File Analysis menu (hash, file type, strings, hex, EXIF, carving); action log |
| 1.0 | MMLS, FLS, ICAT |

---

## License

GNU General Public License v3.0
