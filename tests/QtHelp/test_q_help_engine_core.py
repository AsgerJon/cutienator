"""
TestQHelpEngineCore asks each function of QHelpEngineCore what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtHelp import QHelpEngineCore
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHelpEngineCore(CharonTest):
  """The functions of QHelpEngineCore."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHelpEngineCore('Hello World')
    self.other = QHelpEngineCore('abcdefgh')

  def test_is_read_only(self) -> None:
    """What 'isReadOnly' answers."""
    one, other = self.one, self.other
    #  bool QHelpEngineCore::isReadOnly() const
    self.assertAnswer(one.isReadOnly(), True)
    self.assertAnswer(other.isReadOnly(), True)

  def test_current_filter(self) -> None:
    """What 'currentFilter' answers."""
    one, other = self.one, self.other
    #  QString QHelpEngineCore::currentFilter() const
    self.assertAnswer(one.currentFilter(), '')
    self.assertAnswer(other.currentFilter(), '')

  def test_auto_save_filter(self) -> None:
    """What 'autoSaveFilter' answers."""
    one, other = self.one, self.other
    #  bool QHelpEngineCore::autoSaveFilter() const
    self.assertAnswer(one.autoSaveFilter(), True)
    self.assertAnswer(other.autoSaveFilter(), True)

  def test_uses_filter_engine(self) -> None:
    """What 'usesFilterEngine' answers."""
    one, other = self.one, self.other
    #  bool QHelpEngineCore::usesFilterEngine() const
    self.assertAnswer(one.usesFilterEngine(), False)
    self.assertAnswer(other.usesFilterEngine(), False)

  def test_set_read_only(self) -> None:
    """What 'setReadOnly' answers."""
    one, other = self.one, self.other
    #  void QHelpEngineCore::setReadOnly(bool enable)
    one.setReadOnly(True)
    other.setReadOnly(False)
    self.assertAnswer(other.isReadOnly(), False)

  def test_set_collection_file(self) -> None:
    """What 'setCollectionFile' answers."""
    one, other = self.one, self.other
    #  void QHelpEngineCore::setCollectionFile(const QString &fileName)
    one.setCollectionFile('Hello World')
    other.setCollectionFile('abcdefgh')

  def test_set_current_filter(self) -> None:
    """What 'setCurrentFilter' answers."""
    one, other = self.one, self.other
    #  void QHelpEngineCore::setCurrentFilter(const QString &filterName)
    one.setCurrentFilter('Hello World')
    self.assertAnswer(one.currentFilter(), 'Hello World')
    other.setCurrentFilter('abcdefgh')
    self.assertAnswer(other.currentFilter(), 'abcdefgh')

  def test_set_auto_save_filter(self) -> None:
    """What 'setAutoSaveFilter' answers."""
    one, other = self.one, self.other
    #  void QHelpEngineCore::setAutoSaveFilter(bool save)
    one.setAutoSaveFilter(True)
    other.setAutoSaveFilter(False)
    self.assertAnswer(other.autoSaveFilter(), False)

  def test_set_uses_filter_engine(self) -> None:
    """What 'setUsesFilterEngine' answers."""
    one, other = self.one, self.other
    #  void QHelpEngineCore::setUsesFilterEngine(bool uses)
    one.setUsesFilterEngine(True)
    self.assertAnswer(one.usesFilterEngine(), True)
    other.setUsesFilterEngine(False)

  def test_made(self) -> None:
    """What a new QHelpEngineCore answers."""
    #  QHelpEngineCore::QHelpEngineCore(const QString &collectionFile,
    #      QObject *parent)
    parent = QObject()
    made = QHelpEngineCore('Hello World', parent)
    parent2 = QObject()
    made = QHelpEngineCore('abcdefgh', parent2)
    made = QHelpEngineCore('Hello World')

  def test_setup_started(self) -> None:
    """What 'setupStarted' answers."""
    one, other = self.one, self.other
    #  void QHelpEngineCore::setupStarted()
    self.assertEmits(one.setupStarted, (), ())
    self.assertEmits(other.setupStarted, (), ())

  def test_setup_finished(self) -> None:
    """What 'setupFinished' answers."""
    one, other = self.one, self.other
    #  void QHelpEngineCore::setupFinished()
    self.assertEmits(one.setupFinished, (), ())
    self.assertEmits(other.setupFinished, (), ())

  def test_warning(self) -> None:
    """What 'warning' answers."""
    one, other = self.one, self.other
    #  void QHelpEngineCore::warning(const QString &msg)
    self.assertEmits(one.warning, ('Hello World',), ('Hello World',))
    self.assertEmits(other.warning, ('abcdefgh',), ('abcdefgh',))

  def test_current_filter_changed(self) -> None:
    """What 'currentFilterChanged' answers."""
    one, other = self.one, self.other
    #  void QHelpEngineCore::currentFilterChanged(const QString &newFilter)
    self.assertEmits(
        one.currentFilterChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.currentFilterChanged, ('abcdefgh',), ('abcdefgh',))

  def test_readers_about_to_be_invalidated(self) -> None:
    """What 'readersAboutToBeInvalidated' answers."""
    one, other = self.one, self.other
    #  void QHelpEngineCore::readersAboutToBeInvalidated()
    self.assertEmits(one.readersAboutToBeInvalidated, (), ())
    self.assertEmits(other.readersAboutToBeInvalidated, (), ())
