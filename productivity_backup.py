def search_files(self, filename, open_first=False):

    home = Path.home()

    folders = [
        home / "Desktop",
        home / "Documents",
        home / "Downloads"
    ]

    matches = []

    filename = filename.lower().strip()

    for folder in folders:

        if not folder.exists():
            continue

        try:
            for path in folder.rglob("*"):

                if path.is_file() and filename in path.name.lower():
                    matches.append(path)

        except (PermissionError, OSError):
            continue

    if not matches:
        return f"Mujhe {filename} file nahi mili."

    matches.sort(key=lambda p: p.name.lower())

    if open_first:
        try:
            os.startfile(str(matches[0]))
            return f"File open ho gayi: {matches[0]}"
        except Exception as e:
            return f"File open nahi hui: {e}"

    result = "Mujhe ye files mili hain:\n"

    for path in matches[:10]:
        result += f"\n{path}"

    return result