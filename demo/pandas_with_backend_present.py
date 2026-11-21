#! /usr/bin/env python

from pathlib import Path

import pandas as pd


def _generate_squares(limit: int = 12) -> pd.DataFrame:
    nums = list(range(1, limit + 1))
    return pd.DataFrame(
        {
            "n": nums,
            "square": (n**2 for n in nums),
        }
    )


def _create_if_needed(file: Path) -> None:
    if not file.exists():
        df = _generate_squares()
        df.to_parquet(file, index=False)


TEMP = Path("/tmp")
FILE = TEMP / "example_data.parquet"


def main(file: Path = FILE) -> None:
    _create_if_needed(file)

    df = pd.read_parquet(file).set_index("n")
    print(df.tail(3))


if __name__ == "__main__":
    main()
