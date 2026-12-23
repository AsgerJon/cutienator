"""
The ledger's P216: a QTranslator a program writes. One that has no translation
says so, by an empty text, by None or by what Qt's own gave, and Qt asks the
next one and shows the text itself at last.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import unittest
from typing import Any, Optional

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QCoreApplication, QObject  # NOQA
from cutienator.QtCore import QTranslator  # NOQA
from cutienator.occult import NoText  # NOQA


class Words(QTranslator):
  """Knows a few words, and says 'nothing' for the others."""

  def __init__(self, nothing: Any, **words: str) -> None:
    """What it gives for a word it does not know, and those it knows."""
    super().__init__()
    self.nothing, self.words, self.asked = nothing, words, []

  def translate(
      self,
      context: str,
      sourceText: str,
      disambiguation: Optional[str] = None,
      n: int = -1,
  ) -> Optional[str]:
    """As Qt's own."""
    self.asked.append((context, sourceText, disambiguation, n))
    if sourceText in self.words:
      return self.words[sourceText]
    if self.nothing == 'super':
      return super().translate(context, sourceText, disambiguation, n)
    return self.nothing


class TestTranslators(unittest.TestCase):
  """
  'QCoreApplication.translate' with translators of a program.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = QCoreApplication.instance() or QCoreApplication(['p216'])

  def _install(self, *translators: Words) -> None:
    """Installs them, the last to be asked first, for one test."""
    for one in translators:
      self.assertTrue(QCoreApplication.installTranslator(one))
      self.addCleanup(QCoreApplication.removeTranslator, one)

  def test_a_word_it_does_not_know(self) -> None:
    """It is shown as it is, whatever says that there is none."""
    for nothing in (None, '', 'super'):
      with self.subTest(nothing=nothing):
        words = Words(nothing, Open='Aabn')
        self.assertTrue(QCoreApplication.installTranslator(words))
        try:
          translate = QCoreApplication.translate
          self.assertEqual(translate('Menu', 'Open'), 'Aabn')
          self.assertEqual(translate('Menu', 'Close'), 'Close')
          self.assertEqual(translate('Menu', 'Close', 'a door'), 'Close')
          self.assertEqual(translate('Menu', '%n doors', None, 3), '3 doors')
          self.assertEqual(QObject.tr('Close'), 'Close')
          self.assertEqual(words.asked[1:], [
              ('Menu', 'Close', None, -1), ('Menu', 'Close', 'a door', -1),
              ('Menu', '%n doors', None, 3), ('QObject', 'Close', None, -1)])
        finally:
          QCoreApplication.removeTranslator(words)

  def test_the_next_one_is_asked(self) -> None:
    """The last installed comes first."""
    first, second = Words(None, Open='one', Close='one'), Words(
        '', Open='two')
    self._install(first, second)
    self.assertEqual(QCoreApplication.translate('Menu', 'Open'), 'two')
    self.assertEqual(QCoreApplication.translate('Menu', 'Close'), 'one')
    self.assertEqual(QCoreApplication.translate('Menu', 'Save'), 'Save')
    self.assertEqual([len(first.asked), len(second.asked)], [2, 3])

  def test_something_else_is_refused(self) -> None:
    """A number is no text."""
    self._install(Words(5))
    with self.assertRaises(TypeError):
      QCoreApplication.translate('Menu', 'Open')

  def test_what_no_text_is(self) -> None:
    """To Python it is an empty 'str'."""
    self.assertEqual(NoText(), '')
    self.assertIsInstance(NoText(), str)


if __name__ == '__main__':
  unittest.main()
