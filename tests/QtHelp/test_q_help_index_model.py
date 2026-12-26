"""
TestQHelpIndexModel asks each function of QHelpIndexModel what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QModelIndex
from cutienator.QtHelp import QHelpEngine, QHelpIndexModel
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHelpIndexModel(CharonTest):
  """The functions of QHelpIndexModel."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QHelpEngine('a.qhc')
    otherHolder = self.otherHolder = QHelpEngine('a.qhc')
    self.one = oneHolder.indexModel()
    self.other = otherHolder.indexModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHelpIndexModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QHelpIndexModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QHelpIndexModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QHelpIndexModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHelpIndexModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHelpIndexModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_creating_index(self) -> None:
    """What 'isCreatingIndex' answers."""
    one, other = self.one, self.other
    #  bool QHelpIndexModel::isCreatingIndex() const
    self.assertAnswer(one.isCreatingIndex(), False)
    self.assertAnswer(other.isCreatingIndex(), False)

  def test_help_engine(self) -> None:
    """What 'helpEngine' answers."""
    one, other = self.one, self.other
    #  QHelpEngineCore *QHelpIndexModel::helpEngine() const
    self.assertIs(type(one.helpEngine()), QHelpEngine)
    self.assertIs(type(other.helpEngine()), QHelpEngine)

  def test_create_index_for_current_filter(self) -> None:
    """What 'createIndexForCurrentFilter' answers."""
    one, other = self.one, self.other
    #  void QHelpIndexModel::createIndexForCurrentFilter()
    one.createIndexForCurrentFilter()
    self.assertAnswer(one.isCreatingIndex(), True)
    other.createIndexForCurrentFilter()
    self.assertAnswer(other.isCreatingIndex(), True)

  def test_create_index(self) -> None:
    """What 'createIndex' answers."""
    one, other = self.one, self.other
    #  void QHelpIndexModel::createIndex(const QString &customFilterName)
    one.createIndex('Hello World')
    self.assertAnswer(one.isCreatingIndex(), True)
    other.createIndex('abcdefgh')
    self.assertAnswer(other.isCreatingIndex(), True)

  def test_filter(self) -> None:
    """What 'filter' answers."""
    one, other = self.one, self.other
    #  QModelIndex QHelpIndexModel::filter(const QString &filter, const
    #      QString &wildcard)
    self.assertAnswer(one.filter('Hello World', 'abcdefgh'), QModelIndex())
    self.assertAnswer(other.filter('abcdefgh', 'x=1; y=2'), QModelIndex())
    self.assertAnswer(one.filter('Hello World'), QModelIndex())

  def test_index_creation_started(self) -> None:
    """What 'indexCreationStarted' answers."""
    one, other = self.one, self.other
    #  void QHelpIndexModel::indexCreationStarted()
    self.assertEmits(one.indexCreationStarted, (), ())
    self.assertEmits(other.indexCreationStarted, (), ())

  def test_index_created(self) -> None:
    """What 'indexCreated' answers."""
    one, other = self.one, self.other
    #  void QHelpIndexModel::indexCreated()
    self.assertEmits(one.indexCreated, (), ())
    self.assertEmits(other.indexCreated, (), ())
