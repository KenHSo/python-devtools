from fnmatch import fnmatch
from pathlib import Path


# False sorts before True, so directories appear before files.
def sort_key(entry: Path) -> tuple[bool, str]:
    return not entry.is_dir(), entry.name.casefold()


def is_ignored(entry: Path, patterns: list[str]) -> bool:
    for pattern in patterns:
        directory_only = pattern.endswith("/")
        normalized_pattern = pattern.rstrip("/")

        if directory_only and not entry.is_dir():
            continue

        if fnmatch(entry.name, normalized_pattern):
            return True

    return False


def collect_entries(directory: Path, patterns: list[str]) -> list[Path]:
    entries = []

    for entry in directory.iterdir():
        if entry.name == ".git":
            continue

        if is_ignored(entry, patterns):
            continue

        entries.append(entry)

    return sorted(entries, key=sort_key)


def load_ignore_patterns(gitignore_path: Path) -> list[str]:
    lines = gitignore_path.read_text(encoding="utf-8").splitlines()
    patterns = []

    for line in lines:
        stripped_line = line.strip()

        if stripped_line == "":
            continue

        if stripped_line.startswith("#"):
            continue

        patterns.append(stripped_line)

    return patterns


def print_entries(directory: Path, patterns: list[str], prefix: str) -> None:
    entries = collect_entries(directory, patterns)
    last_index = len(entries) - 1

    for index, entry in enumerate(entries):
        if index == last_index:
            connector = "└──"
            next_level_prefix = prefix + "    "
        else:
            connector = "├──"
            next_level_prefix = prefix + "│   "

        if entry.is_dir():
            print(f"{prefix}{connector} {entry.name}/")
            print_entries(entry, patterns, next_level_prefix)
        else:
            print(f"{prefix}{connector} {entry.name}")


root_directory = Path(".").resolve()
gitignore_path = root_directory / ".gitignore"
ignore_patterns = load_ignore_patterns(gitignore_path)

print(f"{root_directory.name}/")
print_entries(root_directory, ignore_patterns, "")
