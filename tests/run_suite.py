"""Dependency-free runner for the public contract tests."""

from __future__ import annotations

import importlib.util
import inspect
from pathlib import Path
import traceback


TESTS_DIR = Path(__file__).resolve().parent


def main() -> int:
    total = 0
    failures: list[str] = []
    for path in sorted(TESTS_DIR.glob("test_*.py")):
        module_name = f"public_contract_{path.stem}"
        spec = importlib.util.spec_from_file_location(module_name, path)
        if spec is None or spec.loader is None:
            failures.append(f"{path.name}: unable to create import specification")
            continue
        module = importlib.util.module_from_spec(spec)
        try:
            spec.loader.exec_module(module)
        except Exception:
            failures.append(f"{path.name}: import failed\n{traceback.format_exc()}")
            continue
        functions = sorted(
            (
                name,
                value,
            )
            for name, value in vars(module).items()
            if name.startswith("test_")
            and inspect.isfunction(value)
            and value.__module__ == module_name
        )
        for name, function in functions:
            total += 1
            try:
                function()
            except Exception:
                failures.append(
                    f"{path.name}::{name}\n{traceback.format_exc()}"
                )
            else:
                print(f"PASS {path.name}::{name}")
    print(f"TOTAL={total} PASS={total - len(failures)} FAIL={len(failures)}")
    if failures:
        print("\n\n".join(failures))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
