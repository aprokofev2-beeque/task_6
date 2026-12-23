import importlib.util
from pathlib import Path
import pytest


def _load_module(module_name: str, file_name: str):
  path = Path(__file__).resolve().parent / file_name
  spec = importlib.util.spec_from_file_location(module_name, path)
  module = importlib.util.module_from_spec(spec)
  assert spec is not None and spec.loader is not None
  spec.loader.exec_module(module)
  return module


task_3_1 = _load_module("task_3_1", "task_3.1.py")
task_3_2 = _load_module("task_3_2", "task_3.2.py")


@pytest.mark.parametrize(
    ("arr", "expected"),
    [
        ([], 0),
        ([5], 0),
        ([1, 5], 0),
        ([1, 2, 3], 0),
        ([3, 2, 1], 0),
        ([1, 5, 2, 4, 3], 2),
        ([5, 1, 5, 1, 5], 1),
        ([-1, 0, -5, 2, -2], 2),
        ([2, 2, 2], 0),
    ],
)
def test_count_local_maxima(arr: list[int], expected: int) -> None:
  assert task_3_1.count_local_maxima(arr) == expected


def test_task_3_1_main_io(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
  monkeypatch.setattr("builtins.input", lambda: "1 5 2 4 3")
  task_3_1.main()
  captured = capsys.readouterr()
  assert captured.out.strip() == "2"


@pytest.mark.parametrize(
    ("arr", "expected"),
    [
        ([], 0),
        ([42], 1),
        ([1, 1, 1, 1], 1),
        ([1, 2, 3, 4], 4),
        ([1, 2, 2, 3, 1, 4], 4),
        ([-1, -1, 0, 5, 5], 3),
    ],
)
def test_count_distinct_numbers(arr: list[int], expected: int) -> None:
  assert task_3_2.count_distinct_numbers(arr) == expected


def test_task_3_2_main_io(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
  monkeypatch.setattr("builtins.input", lambda: "1 2 2 3 1 4")
  task_3_2.main()
  captured = capsys.readouterr()
  assert captured.out.strip() == "4"