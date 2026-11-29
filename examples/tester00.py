"""LOL"""
#  Apache-2.0 license
#  Copyright (c) 2026 AsgerJon
from __future__ import annotations

from typing import TYPE_CHECKING

from collections.abc import Callable

import sys

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


space: dict[str, Callable] = {'__call__': lambda *a: not a[1] % 2}


class isEven(metaclass=type('_', (type,), space)):
  pass


def parityTest(number: int) -> str:
  if isEven(number):
    infoSpec: str = """'%d' is even!"""
  else:
    infoSpec: str = """'%d' is odd!"""
  return infoSpec % number


def main(*args) -> int:
  for i in (69, 420, 1337, 80085, 8008135,):
    print(parityTest(i))
  else:
    return 0


if __name__ == '__main__':
  sys.exit(main())
