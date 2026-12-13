"""
TestIntegrate20261212Other5 tests what the integration of 2026-12-12
(group other5) changed outside the test modules of its own items: a
line '//  from ...' right after a line of dashes ('//  ----') begins a
piece of Qt's code in the reading of a ritual file by 'Exorcist', as a
line going on with a comment does not. It needs no target file.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import shutil
import tempfile
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.occult import Exorcist

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple

#  A line of dashes, as the ritual files written by hand have them.
_DASHES = '//  %s' % ('-' * 71)


class TestIntegrate20261212Other5(BaseTest):
  """The reading of a ritual file by 'Exorcist', after a line of
  dashes."""

  def _exorcist(self, lines: Tuple[str, ...]) -> Exorcist:
    """An 'Exorcist' reading the lines, written as a ritual file in a
    folder of its own, which goes when the test ends."""
    folder = tempfile.mkdtemp()
    self.addCleanup(shutil.rmtree, folder)
    path = os.path.join(folder, 'q_cutie.cpp')
    with open(path, 'w', encoding='utf-8') as file:
      file.write('\n'.join(lines))
    exorcist = Exorcist()
    exorcist.setRitualFile(path)
    return exorcist

  def test_a_from_line_after_dashes_marks_copied_code(self) -> None:
    """A '//  from' line right after a line of dashes begins a piece of
    Qt's code, to the next mark; one going on with a comment after it
    still marks none, nor does a line of prose going on."""
    lines = (
        '//  Written by hand on 2026-12-12 after QtCore/qcutie.h,',  # 1
        "//  from Qt's source. Kept as it is when the generator runs",  # 2
        '#include <QtCore/qglobal.h>',  # 3
        _DASHES,  # 4
        '//  from src/a.cpp, line 1, as _Z1av',  # 5
        'int a() { return 1; }',  # 6
        _DASHES,  # 7
        '//  from src/b.cpp, line 2',  # 8
        '//  from there, a comment going on',  # 9
        'int b() { return 2; }',  # 10
    )
    exorcist = self._exorcist(lines)
    copied = [i for i in exorcist.getItems() if i[0] == 'copied']
    self.assertEqual(copied, [
        ('copied', 'src/a.cpp, line 1, as _Z1av', 5, 6),
        ('copied', 'src/b.cpp, line 2', 8, 10),
    ])

  def test_a_from_line_after_a_short_dash_line_marks_none(self) -> None:
    """A comment line of fewer than 20 dashes is a comment like any
    other: a '//  from' line after it goes on with it."""
    lines = (
        '#include <QtCore/qglobal.h>',  # 1
        '//  ----------',  # 2
        '//  from src/a.cpp, line 1',  # 3
        'int a() { return 1; }',  # 4
    )
    exorcist = self._exorcist(lines)
    self.assertEqual(
        [i for i in exorcist.getItems() if i[0] == 'copied'], [])
