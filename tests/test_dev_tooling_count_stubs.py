"""Regression tests of count_stubs.py, finding 43."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import io
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from typing import Tuple

#  The tooling lives in 'bin' of the repository, beside 'src'.
BIN = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'bin')
if BIN not in sys.path:
  sys.path.insert(0, BIN)

from dev_tooling import count_stubs  # noqa: E402

TEXT = '''"""The cute class."""
from __future__ import annotations


class QOuter:
  """Outer."""

  @staticmethod
  def top(*__, **_) -> Never:
    """Qt's 'void QOuter::top()': no cute class yet."""
    raise NotImplementedError

  class Inner:
    """Inner."""

    @staticmethod
    def link(*__, **_) -> Never:
      """
      - Qt's 'QOuter::Inner::link': a template: a pattern and no single
        function.
      - Qt's 'QOuter::Inner::other': no cute class yet.
      """
      raise NotImplementedError

    class Deeper:
      """Deeper."""

      @staticmethod
      def deep(*__, **_) -> Never:
        """Qt's 'QOuter::Inner::Deeper::deep()': no cute class yet."""
        raise NotImplementedError
'''

BAD = '''class QBad:
  @staticmethod
  def odd(*__, **_) -> Never:
    """Not said the usual way."""
    raise NotImplementedError
'''


class TestCountStubs(unittest.TestCase):
  """Finding 43."""

  def _run(self, text: str) -> Tuple[str, str]:
    """Counts the stubs of one class file of 'text' in a folder of the
    test's own, and gives what count_stubs printed and the detail it
    wrote."""
    out = tempfile.mkdtemp()
    os.mkdir(os.path.join(out, 'QtFake'))
    path = os.path.join(out, 'QtFake', '_q_outer.py')
    detail = os.path.join(out, 'detail.tsv')
    with open(path, 'w') as file:
      file.write(text)

    def clean() -> None:
      """Removes the files and folders the test wrote."""
      os.remove(path)
      if os.path.exists(detail):
        os.remove(detail)
      os.rmdir(os.path.join(out, 'QtFake'))
      os.rmdir(out)

    self.addCleanup(clean)
    said = io.StringIO()
    argv = sys.argv
    sys.argv = ['count_stubs.py', out, detail]
    try:
      with redirect_stdout(said):
        count_stubs.main()
    finally:
      sys.argv = argv
    with open(detail) as file:
      return said.getvalue(), file.read()

  def test_nested_stubs_are_counted(self) -> None:
    """Stubs of classes inside classes, however deep, count."""
    said, detail = self._run(TEXT)
    self.assertIn('4 stubbed functions', said)
    self.assertIn('QOuter::Inner::link', detail)
    self.assertIn('QOuter::Inner::other', detail)
    self.assertIn('QOuter::Inner::Deeper::deep()', detail)
    self.assertIn('void QOuter::top()', detail)

  def test_unusual_stub_raises(self) -> None:
    """A stub whose docstring names no function of Qt is not passed
    over."""
    with self.assertRaises(ValueError) as caught:
      self._run(BAD)
    self.assertIn("'odd'", str(caught.exception))


if __name__ == '__main__':
  unittest.main()
