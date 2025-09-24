from pydantic import BaseModel
from pydantic_ai import Tool


class ReadFileArgs(BaseModel):
    path: str


@Tool
def read_file(args: ReadFileArgs) -> str:
    """Read file content"""
    try:
        with open(args.path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error: {e}"
