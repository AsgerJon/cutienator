"""
The ledger's P83: a QXmlInputSource and a Qt3DRender.QTextureData
cannot be copied. Qt writes no copy constructor for either, and the one
C++ writes itself copies only the address of the data the object holds:
the copy and the original both removed that data, and the program ended
with 'free(): double free', in a program of C++ alone as well. Python
refuses the copy with TypeError, by hand, on 2026-12-13; see
'bin/dev_tooling/by_hand.txt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import os
import subprocess
import sys
from typing import TYPE_CHECKING
from unittest import SkipTest, TestCase, main

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable

#  A program that tries each copy and lets every object go: it ends with
#  0 where no copy reached C++.
CHILD = """
import copy
import gc
import sys
from cutienator.QtCore5Compat import QXmlInputSource
try:
  from cutienator.Qt3DRender import QTextureData
  made = [QXmlInputSource(), QTextureData()]
  for one in made:
    one._getUglySide()
except NotImplementedError:
  made = [QXmlInputSource()]
  made[0]._getUglySide()
refused = 0
for one in made:
  for copying in (copy.copy, copy.deepcopy, type(one)):
    try:
      copying(one)
    except TypeError:
      refused += 1
del made, one
gc.collect()
sys.stdout.write('refused %d' % refused)
"""


class TestLedgerP83CopiesRefused(TestCase):
  """A copy Qt would remove twice is refused in Python."""

  @staticmethod
  def _orSkip(make: Callable[[], Any]) -> Any:
    """Gives what 'make' gives; skips where the package of Qt is not
    installed on this machine."""
    try:
      return make()
    except NotImplementedError as error:
      raise SkipTest(str(error)[:120])

  def _checkRefused(self, one: Any) -> None:
    """Each of the three ways to copy raises TypeError, and the object
    itself still answers."""
    for copying in (copy.copy, copy.deepcopy, type(one)):
      with self.assertRaises(TypeError) as caught:
        copying(one)
      self.assertIn('cannot be copied', str(caught.exception))

  def test_xml_input_source(self) -> None:
    """A QXmlInputSource is not copied, and stays usable."""
    from cutienator.QtCore5Compat import QXmlInputSource

    def make() -> Any:
      """Makes one, C++ object and all."""
      source = QXmlInputSource()
      source._getUglySide()
      return source

    source = self._orSkip(make)
    self._checkRefused(source)
    source.setData('<a/>')
    self.assertEqual(str(source.data()), '<a/>')

  def test_texture_data(self) -> None:
    """A Qt3DRender.QTextureData is not copied, and stays usable."""

    def make() -> Any:
      """Makes one, C++ object and all."""
      from cutienator.Qt3DRender import QTextureData
      data = QTextureData()
      data._getUglySide()
      return data

    data = self._orSkip(make)
    self._checkRefused(data)
    data.setWidth(4)
    self.assertEqual(data.width(), 4)

  def test_the_other_constructors_stay(self) -> None:
    """The constructors that copy nothing make an object as before."""
    from cutienator.QtCore import QBuffer
    from cutienator.QtCore5Compat import QXmlInputSource
    device = QBuffer()
    source = self._orSkip(lambda: QXmlInputSource(device))
    self.assertIsInstance(source, QXmlInputSource)
    source.setData('<b/>')
    self.assertEqual(str(source.data()), '<b/>')
    del source
    gc.collect()

  def test_the_program_ends_well(self) -> None:
    """A program that tries every copy and lets the objects go ends with
    0: no copy reached C++, so nothing is removed twice."""
    env = dict(os.environ, QT_QPA_PLATFORM='offscreen')
    done = subprocess.run(
        [sys.executable, '-B', '-c', CHILD], env=env,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    text = done.stdout.decode()
    if done.returncode and b'NotImplementedError' in done.stderr:
      raise SkipTest('QtCore5Compat is not installed on this machine')
    self.assertEqual(done.returncode, 0, done.stderr.decode()[-600:])
    self.assertIn(text, ('refused 3', 'refused 6'))


if __name__ == '__main__':
  main()
