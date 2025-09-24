from pathlib import Path
from typing import List
from pydantic import BaseModel
from pydantic_ai import Tool


class ListFilesArgs(BaseModel):
    directory: str


@Tool
def list_files(args: ListFilesArgs) -> List[str]:
    """List files in directory"""
    try:
        directory = Path(args.directory)
        return [f.name for f in directory.iterdir() if f.is_file()]
    except Exception as e:
        return [f"Error: {e}"]
