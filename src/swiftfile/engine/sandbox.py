"""AST sandbox validator and locked-down builtins for TaxPack restricted-Python modules."""

from __future__ import annotations

import ast
from typing import Any


class SandboxViolationError(ValueError):
    """Raised when a TaxPack Python module violates the restricted-Python sandbox policy."""


DISALLOWED_CALL_NAMES: frozenset[str] = frozenset(
    {
        "__import__",
        "breakpoint",
        "compile",
        "delattr",
        "dir",
        "eval",
        "exec",
        "getattr",
        "globals",
        "hasattr",
        "input",
        "locals",
        "open",
        "setattr",
        "type",
        "vars",
    }
)

SAFE_PYTHON_BUILTINS: dict[str, Any] = {
    "abs": abs,
    "all": all,
    "any": any,
    "bool": bool,
    "dict": dict,
    "enumerate": enumerate,
    "False": False,
    "float": float,
    "int": int,
    "isinstance": isinstance,
    "len": len,
    "list": list,
    "max": max,
    "min": min,
    "None": None,
    "range": range,
    "round": round,
    "set": set,
    "sorted": sorted,
    "str": str,
    "sum": sum,
    "True": True,
    "tuple": tuple,
    "zip": zip,
}


def validate_dsl_ast(source: str, *, filename: str = "<taxpack>") -> ast.Module:
    """Parse and statically validate a TaxPack rule/decision module against sandbox rules."""
    try:
        tree = ast.parse(source, filename=filename)
    except SyntaxError as exc:
        raise SandboxViolationError(f"Syntax error in {filename}: {exc}") from exc

    for stmt in tree.body:
        if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant) and isinstance(
            stmt.value.value, str
        ):
            continue  # Module docstring
        if isinstance(stmt, ast.FunctionDef):
            continue
        raise SandboxViolationError(
            f"{filename}:{getattr(stmt, 'lineno', 1)}: disallowed top-level statement "
            f"{type(stmt).__name__} (only decorated function definitions are permitted)"
        )

    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            raise SandboxViolationError(
                f"{filename}:{node.lineno}: imports are forbidden in TaxPack rules"
            )
        if isinstance(node, (ast.AsyncFunctionDef, ast.ClassDef, ast.Global, ast.Nonlocal)):
            raise SandboxViolationError(
                f"{filename}:{node.lineno}: disallowed construct {type(node).__name__}"
            )
        if isinstance(node, ast.Attribute) and node.attr.startswith("__") and node.attr.endswith(
            "__"
        ):
            raise SandboxViolationError(
                f"{filename}:{node.lineno}: dunder attribute access {node.attr!r} is forbidden"
            )
        if isinstance(node, ast.Name) and node.id.startswith("__") and node.id.endswith("__"):
            raise SandboxViolationError(
                f"{filename}:{node.lineno}: dunder name {node.id!r} is forbidden"
            )
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in DISALLOWED_CALL_NAMES
        ):
            raise SandboxViolationError(
                f"{filename}:{node.lineno}: call to {node.func.id!r} is forbidden"
            )

    return tree


def exec_sandboxed_module(
    source: str,
    *,
    filename: str,
    env: dict[str, Any],
) -> None:
    """AST-validate and execute a TaxPack rule/decision module in a locked-down environment."""
    tree = validate_dsl_ast(source, filename=filename)
    code = compile(tree, filename, "exec")
    exec_env = dict(env)
    exec_env["__builtins__"] = SAFE_PYTHON_BUILTINS
    exec(code, exec_env)  # noqa: S102
