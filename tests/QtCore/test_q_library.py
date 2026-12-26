"""
TestQLibrary asks each function of QLibrary what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLibrary, QObject

from tests.charon_test import CharonTest


class TestQLibrary(CharonTest):
  """The functions of QLibrary."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLibrary()
    self.other = QLibrary()

  def test_file_name(self) -> None:
    """What 'fileName' answers."""
    one, other = self.one, self.other
    #  QString QLibrary::fileName() const
    self.assertAnswer(one.fileName(), '')
    self.assertAnswer(other.fileName(), '')

  def test_load_hints(self) -> None:
    """What 'loadHints' answers."""
    one, other = self.one, self.other
    #  LoadHints QLibrary::loadHints() const
    self.assertAnswer(one.loadHints(), QLibrary.LoadHints(0))
    self.assertAnswer(other.loadHints(), QLibrary.LoadHints(0))

  def test_set_file_name(self) -> None:
    """What 'setFileName' answers."""
    one, other = self.one, self.other
    #  void QLibrary::setFileName(const QString &fileName)
    one.setFileName('Hello World')
    self.assertAnswer(one.fileName(), 'Hello World')
    other.setFileName('abcdefgh')
    self.assertAnswer(other.fileName(), 'abcdefgh')

  def test_set_load_hints(self) -> None:
    """What 'setLoadHints' answers."""
    one, other = self.one, self.other
    #  void QLibrary::setLoadHints(LoadHints hints)
    one.setLoadHints(QLibrary.LoadHints.ResolveAllSymbolsHint)
    self.assertAnswer(
        one.loadHints(), QLibrary.LoadHints.ResolveAllSymbolsHint)
    other.setLoadHints(QLibrary.LoadHints.DeepBindHint)
    self.assertAnswer(other.loadHints(), QLibrary.LoadHints.DeepBindHint)

  def test_made(self) -> None:
    """What a new QLibrary answers."""
    #  QLibrary::QLibrary(QObject *parent)
    parent = QObject()
    made = QLibrary(parent)
    parent2 = QObject()
    made = QLibrary(parent2)
    made = QLibrary()
    #  QLibrary::QLibrary(const QString &fileName, QObject *parent)
    parent3 = QObject()
    made = QLibrary('Hello World', parent3)
    self.assertAnswer(made.fileName(), 'Hello World')
    parent4 = QObject()
    made = QLibrary('abcdefgh', parent4)
    self.assertAnswer(made.fileName(), 'abcdefgh')
    made = QLibrary('Hello World')
    self.assertAnswer(made.fileName(), 'Hello World')
    #  QLibrary::QLibrary(const QString &fileName, int verNum, QObject
    #      *parent)
    parent5 = QObject()
    made = QLibrary('Hello World', 2, parent5)
    self.assertAnswer(made.fileName(), 'Hello World')
    parent6 = QObject()
    made = QLibrary('abcdefgh', 3, parent6)
    self.assertAnswer(made.fileName(), 'abcdefgh')
    made = QLibrary('Hello World', 2)
    self.assertAnswer(made.fileName(), 'Hello World')
    #  QLibrary::QLibrary(const QString &fileName, const QString &version,
    #      QObject *parent)
    parent7 = QObject()
    made = QLibrary('Hello World', 'abcdefgh', parent7)
    self.assertAnswer(made.fileName(), 'Hello World')
    parent8 = QObject()
    made = QLibrary('abcdefgh', 'x=1; y=2', parent8)
    self.assertAnswer(made.fileName(), 'abcdefgh')
    made = QLibrary('Hello World', 'abcdefgh')
    self.assertAnswer(made.fileName(), 'Hello World')
