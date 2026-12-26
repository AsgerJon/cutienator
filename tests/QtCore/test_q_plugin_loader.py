"""
TestQPluginLoader asks each function of QPluginLoader what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLibrary, QObject, QPluginLoader

from tests.charon_test import CharonTest


class TestQPluginLoader(CharonTest):
  """The functions of QPluginLoader."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPluginLoader()
    self.other = QPluginLoader()

  def test_file_name(self) -> None:
    """What 'fileName' answers."""
    one, other = self.one, self.other
    #  QString QPluginLoader::fileName() const
    self.assertAnswer(one.fileName(), '')
    self.assertAnswer(other.fileName(), '')

  def test_load_hints(self) -> None:
    """What 'loadHints' answers."""
    one, other = self.one, self.other
    #  QLibrary::LoadHints QPluginLoader::loadHints() const
    self.assertAnswer(one.loadHints(), QLibrary.LoadHints.PreventUnloadHint)
    self.assertAnswer(
        other.loadHints(), QLibrary.LoadHints.PreventUnloadHint)

  def test_set_file_name(self) -> None:
    """What 'setFileName' answers."""
    one, other = self.one, self.other
    #  void QPluginLoader::setFileName(const QString &fileName)
    one.setFileName('Hello World')
    other.setFileName('abcdefgh')

  def test_set_load_hints(self) -> None:
    """What 'setLoadHints' answers."""
    one, other = self.one, self.other
    #  void QPluginLoader::setLoadHints(QLibrary::LoadHints loadHints)
    one.setLoadHints(QLibrary.LoadHints.ResolveAllSymbolsHint)
    self.assertAnswer(
        one.loadHints(), QLibrary.LoadHints.ResolveAllSymbolsHint)
    other.setLoadHints(QLibrary.LoadHints.DeepBindHint)
    self.assertAnswer(other.loadHints(), QLibrary.LoadHints.DeepBindHint)

  def test_made(self) -> None:
    """What a new QPluginLoader answers."""
    #  QPluginLoader::QPluginLoader(QObject *parent)
    parent = QObject()
    made = QPluginLoader(parent)
    parent2 = QObject()
    made = QPluginLoader(parent2)
    made = QPluginLoader()
    #  QPluginLoader::QPluginLoader(const QString &fileName, QObject *parent)
    parent3 = QObject()
    made = QPluginLoader('Hello World', parent3)
    parent4 = QObject()
    made = QPluginLoader('abcdefgh', parent4)
    made = QPluginLoader('Hello World')
