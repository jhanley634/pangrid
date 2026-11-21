#! /usr/bin/env python

from pathlib import Path

import pandas as pd

TEMP = Path("/tmp")
FILE = TEMP / "example_data.parquet"


def main(file: Path = FILE) -> None:
    pd.read_parquet(file)


if __name__ == "__main__":
    main()
