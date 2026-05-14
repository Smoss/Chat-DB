from langchain.tools import tool
from os import walk


@tool
def readFile(fileName: str) -> str:
    """Read the file to retrieve data about the subject

    Args:
        fileName: The name of the file to read
    """
    with open(f".db/{fileName}", "r") as file:
        text = file.read()
    return text


@tool
def writeFile(fileName: str, content: str) -> str:
    """Write the content to the file to store information about the topic

    Args:
        fileName: The name of the file to write
        content: The content to write to the file
    """
    with open(f".db/{fileName}", "w") as file:
        file.write(content)
    return content


@tool
def get_files() -> str:
    """Get all of the available file names, doesn't return content"""
    files = []
    for _, _, filenames in walk(".db"):
        files.extend(filenames)
    return "\n".join(files)
