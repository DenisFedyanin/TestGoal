import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fizzbuzz import fizzbuzz  # noqa: E402


@pytest.mark.parametrize(
    "n,expected",
    [
        (1, "1"),
        (2, "2"),
        (3, "Fizz"),
        (5, "Buzz"),
        (15, "FizzBuzz"),
        (100, "Buzz"),
        (99, "Fizz"),
        (98, "98"),
    ],
)
def test_fizzbuzz_values(n, expected):
    assert fizzbuzz(n) == expected


@pytest.mark.parametrize("n", [0, -1, 101, 1000])
def test_fizzbuzz_out_of_range(n):
    with pytest.raises(ValueError):
        fizzbuzz(n)


@pytest.mark.parametrize("n", ["15", 1.0, None, True])
def test_fizzbuzz_wrong_type(n):
    with pytest.raises(TypeError):
        fizzbuzz(n)


def test_cli_fizzbuzz():
    repo = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, str(repo / "fizzbuzz.py"), "15"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert result.stdout.strip() == "FizzBuzz"


def test_cli_bad_input():
    repo = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, str(repo / "fizzbuzz.py"), "abc"],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
