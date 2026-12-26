"""
TestQWebEngineHistoryModel asks each function of QWebEngineHistoryModel what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QHash, QModelIndex, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineHistoryModel, QWebEnginePage

from tests.charon_test import CharonTest


class TestQWebEngineHistoryModel(CharonTest):
  """The functions of QWebEngineHistoryModel."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QWebEnginePage()
    otherHolder = self.otherHolder = QWebEnginePage()
    self.one = oneHolder.history().itemsModel()
    self.other = otherHolder.history().itemsModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWebEngineHistoryModel::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QWebEngineHistoryModel.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWebEngineHistoryModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QWebEngineHistoryModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWebEngineHistoryModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWebEngineHistoryModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QWebEngineHistoryModel::rowCount(const QModelIndex &parent) const
    self.assertAnswer(one.rowCount(QModelIndex()), 0)
    self.assertAnswer(other.rowCount(QModelIndex()), 0)
    self.assertAnswer(one.rowCount(), 0)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QWebEngineHistoryModel::data(const QModelIndex &index, int
    #      role) const
    self.assertAnswer(one.data(QModelIndex(), 2), QVariant())
    self.assertAnswer(other.data(QModelIndex(), 3), QVariant())
    self.assertAnswer(one.data(QModelIndex()), QVariant())

  def test_role_names(self) -> None:
    """What 'roleNames' answers."""
    one, other = self.one, self.other
    #  QHash<int, QByteArray> QWebEngineHistoryModel::roleNames() const
    self.assertAnswer(
        one.roleNames(),
        QHash[int, QByteArray](
            {
                0: QByteArray(b'display'),
                256: QByteArray(b'url'),
                257: QByteArray(b'title'),
                258: QByteArray(b'offset'),
                259: QByteArray(b'icon'),
                3: QByteArray(b'toolTip')}))
    self.assertAnswer(
        other.roleNames(),
        QHash[int, QByteArray](
            {
                0: QByteArray(b'display'),
                256: QByteArray(b'url'),
                257: QByteArray(b'title'),
                258: QByteArray(b'offset'),
                259: QByteArray(b'icon'),
                3: QByteArray(b'toolTip')}))

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QWebEngineHistoryModel::reset()
    one.reset()
    other.reset()
