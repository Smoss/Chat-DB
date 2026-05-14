from os import walk


def get_files() -> list[str]:
    files = []
    for _, _, filenames in walk(".db"):
        files.extend(filenames)
    return files
