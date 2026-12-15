#!/usr/bin/env python3
"""Run test_merge_output.py when pytest is not installed.

The delivery tests use only fixtures, one-argument parametrize and skip, so a 60-line shim
is enough and the suite stays the single source of truth. Exit code 0 = all green.

Run from <dataset>/translation:
    python run_tests.py
"""
import importlib.util
import inspect
import pathlib
import sys
import types


class Skipped(Exception):
    pass


def _fixture(*args, **kwargs):
    def deco(fn):
        fn._is_fixture = True
        return fn
    return deco(args[0]) if args and callable(args[0]) else deco


def _parametrize(argnames, argvalues):
    def deco(fn):
        fn._params = (argnames, list(argvalues))
        return fn
    return deco


def _skip(msg=""):
    raise Skipped(msg)


shim = types.ModuleType("pytest")
shim.fixture = _fixture
shim.mark = types.SimpleNamespace(parametrize=_parametrize)
shim.skip = _skip
sys.modules["pytest"] = shim

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("delivery_tests", HERE / "test_merge_output.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

fixtures = {n: f for n, f in vars(mod).items()
            if callable(f) and getattr(f, "_is_fixture", False)}
cache = {}


def fixture_value(name):
    if name not in cache:
        cache[name] = fixtures[name]()
    return cache[name]


passed = failed = skipped = 0
for name, fn in [(n, f) for n, f in vars(mod).items()
                 if n.startswith("test_") and callable(f)]:
    combos = [{}]
    if getattr(fn, "_params", None):
        argnames, argvalues = fn._params
        names = ([a.strip() for a in argnames.split(",")]
                 if isinstance(argnames, str) else list(argnames))
        combos = []
        for v in argvalues:
            vals = v if len(names) > 1 and isinstance(v, (tuple, list)) else (v,)
            combos.append(dict(zip(names, vals)))
    for combo in combos:
        kwargs = dict(combo)
        for p in inspect.signature(fn).parameters:
            if p not in kwargs:
                kwargs[p] = fixture_value(p)
        label = name + (f"[{list(combo.values())[0]}]" if combo else "")
        try:
            fn(**kwargs)
            print(f"PASS  {label}")
            passed += 1
        except Skipped as e:
            print(f"SKIP  {label}  {e}")
            skipped += 1
        except AssertionError as e:
            print(f"FAIL  {label}  {e}")
            failed += 1
        except Exception as e:  # noqa: BLE001 - report, do not mask
            print(f"ERROR {label}  {type(e).__name__}: {e}")
            failed += 1

print(f"\n{passed} passed, {failed} failed, {skipped} skipped")
sys.exit(1 if failed else 0)
