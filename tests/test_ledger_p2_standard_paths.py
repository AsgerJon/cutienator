"""
The ledger's P2, one of its seven: the one '__init__' of QStandardPaths
named a ritual no sigil file lists, the copy constructor C++ writes for
a class nobody can make. Written by hand on 2026-12-14: a QStandardPaths
cannot be made, and says so; its functions are called on the class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from unittest import TestCase, main


class TestLedgerP2StandardPaths(TestCase):
  """QStandardPaths is a name for its functions, and makes no object."""

  def test_it_cannot_be_made(self) -> None:
    """Whatever it is given, 'QStandardPaths(...)' raises TypeError."""
    from cutienator.QtCore import QStandardPaths
    for given in ((), (1,), ('text', 2)):
      with self.subTest(given=given):
        with self.assertRaises(TypeError) as caught:
          QStandardPaths(*given)
        self.assertIn('cannot be made', str(caught.exception))

  def test_its_functions_are_called_on_the_class(self) -> None:
    """The functions of the class answer, called on the class."""
    from cutienator.QtCore import QCoreApplication, QStandardPaths
    if QCoreApplication.instance() is None:
      type(self).__application__ = QCoreApplication([])
    Location = QStandardPaths.StandardLocation
    self.assertTrue(str(QStandardPaths.writableLocation(
        Location.TempLocation)))
    self.assertIs(QStandardPaths.isTestModeEnabled(), False)

  def test_it_names_no_ritual_of_a_constructor(self) -> None:
    """The class file names no ritual that makes a QStandardPaths."""
    import cutienator.QtCore._q_standard_paths as module
    with open(module.__file__, 'r', encoding='utf-8') as file:
      text = file.read()
    self.assertNotIn('ritual_ZN14QStandardPathsC', text)
    self.assertIn('It cannot be made', ' '.join(
        module.QStandardPaths.__doc__.split()))


if __name__ == '__main__':
  main()
