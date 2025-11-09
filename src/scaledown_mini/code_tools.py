"""
code_tools.py - Tools for compressing or summarizing code snippets for LLM context.
"""

import ast
import textwrap
from typing import Optional

def remove_comments_and_blank_lines(code: str) -> str:
    """
    Remove comments and empty lines from Python code.

    Args:
        code: Python source as string

    Returns:
        Cleaned code string
    """
    lines = []
    for line in code.splitlines():
        stripped = line.rstrip()
        if stripped.strip().startswith("#") or stripped == "":
            continue
        lines.append(stripped)
    return "\n".join(lines)


def strip_docstrings(source: str) -> str:
    """Remove function/class/module docstrings using AST."""
    try:
        parsed = ast.parse(source)
    except Exception:
        return source

    class DocstringRemover(ast.NodeTransformer):
        def visit_FunctionDef(self, node):
            self.generic_visit(node)
            if node.body and isinstance(node.body[0], ast.Expr) and isinstance(getattr(node.body[0], "value", None), ast.Constant):
                node.body = node.body[1:]
            return node

        def visit_AsyncFunctionDef(self, node):
            return self.visit_FunctionDef(node)

        def visit_ClassDef(self, node):
            self.generic_visit(node)
            if node.body and isinstance(node.body[0], ast.Expr) and isinstance(getattr(node.body[0], "value", None), ast.Constant):
                node.body = node.body[1:]
            return node

        def visit_Module(self, node):
            self.generic_visit(node)
            if node.body and isinstance(node.body[0], ast.Expr) and isinstance(getattr(node.body[0], "value", None), ast.Constant):
                node.body = node.body[1:]
            return node

    try:
        new = DocstringRemover().visit(parsed)
        ast.fix_missing_locations(new)
        compressed = ast.unparse(new)
        return compressed
    except Exception:
        return source


def compress_code(code: str, max_lines: Optional[int] = 120) -> str:
    """
    Compress Python code for LLM context:
    - removes comments & blank lines
    - removes docstrings
    - truncates to max_lines

    Args:
        code: input Python code as string
        max_lines: maximum number of lines to keep

    Returns:
        compressed code string
    """
    if not code:
        return ""

    no_comments = remove_comments_and_blank_lines(code)
    stripped = strip_docstrings(no_comments)
    try:
        dedented = textwrap.dedent(stripped).strip()
    except Exception:
        dedented = stripped

    lines = [l for l in dedented.splitlines() if l.strip()]
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        lines.append("# ...trimmed for LLM context...")
    return "\n".join(lines)


def analyze_code(code: str, max_lines: Optional[int] = 120) -> str:
    """
    Wrapper for compress_code for testing/analysis purposes.

    Args:
        code: input Python code
        max_lines: maximum lines

    Returns:
        compressed/analyzed code
    """
    return compress_code(code, max_lines=max_lines)
