from pydantic import BaseModel
from pydantic_ai import Tool


class WriteFileArgs(BaseModel):
    path: str
    content: str


@Tool
def write_file(args: WriteFileArgs) -> str:
    """Write file content"""
    try:
        with open(args.path, "w", encoding="utf-8") as f:
            f.write(args.content)
        return "File written successfully."
    except Exception as e:
        return f"Error: {e}"
