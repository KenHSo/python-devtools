from pathlib import Path


# False sorts before True, so directories appear before files.
def sort_key(item: Path) -> tuple[bool, str]:
    return not item.is_dir(), item.name.casefold()


directory = Path(".").resolve()

entries = []
for entry in directory.iterdir():
    if entry.name != ".git":
        entries.append(entry)

entries = sorted(entries, key=sort_key)
last_index = len(entries) - 1

print(directory.name + "/")

for index, entry in enumerate(entries):
    if index == last_index:
        connector = "└──"
    else:
        connector = "├──"

    if entry.is_dir():
        print(f"{connector} {entry.name}/")
    else:
        print(f"{connector} {entry.name}")
