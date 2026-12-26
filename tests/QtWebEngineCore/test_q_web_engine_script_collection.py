"""
TestQWebEngineScriptCollection asks each function of
QWebEngineScriptCollection what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineProfile, QWebEngineScript
from cutienator.QtWebEngineCore import QWebEngineScriptCollection

from tests.charon_test import CharonTest


class TestQWebEngineScriptCollection(CharonTest):
  """The functions of QWebEngineScriptCollection."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QWebEngineProfile()
    otherHolder = self.otherHolder = QWebEngineProfile()
    self.one = oneHolder.scripts()
    self.other = otherHolder.scripts()

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineScriptCollection::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QWebEngineScriptCollection::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineScriptCollection::contains(const QWebEngineScript
    #      &value) const
    self.assertAnswer(one.contains(QWebEngineScript()), False)
    self.assertAnswer(other.contains(QWebEngineScript()), False)
    self.assertAnswer(one.contains(QWebEngineScript()), False)
    self.assertAnswer(other.contains(QWebEngineScript()), False)

  def test_find(self) -> None:
    """What 'find' answers."""
    one, other = self.one, self.other
    #  QList<QWebEngineScript> QWebEngineScriptCollection::find(const QString
    #      &name) const
    self.assertEqual(len(one.find('Hello World')), 0)
    self.assertEqual(len(other.find('abcdefgh')), 0)

  def test_to_list(self) -> None:
    """What 'toList' answers."""
    one, other = self.one, self.other
    #  QList<QWebEngineScript> QWebEngineScriptCollection::toList() const
    self.assertEqual(len(one.toList()), 0)
    self.assertEqual(len(other.toList()), 0)

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  void QWebEngineScriptCollection::insert(const QWebEngineScript &a0)
    one.insert(QWebEngineScript())
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.count(), 1)
    self.assertEqual(len(one.toList()), 1)
    other.insert(QWebEngineScript())
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.count(), 1)
    self.assertEqual(len(other.toList()), 1)
    #  void QWebEngineScriptCollection::insert(const QList<QWebEngineScript>
    #      &list)
    one.insert(
        QList[QWebEngineScript](
            [QWebEngineScript(), QWebEngineScript(), QWebEngineScript()]))
    self.assertAnswer(one.count(), 4)
    self.assertEqual(len(one.toList()), 4)
    other.insert(
        QList[QWebEngineScript](
            [QWebEngineScript(), QWebEngineScript(), QWebEngineScript()]))
    self.assertAnswer(other.count(), 4)
    self.assertEqual(len(other.toList()), 4)

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineScriptCollection::remove(const QWebEngineScript &a0)
    self.assertAnswer(one.remove(QWebEngineScript()), False)
    self.assertAnswer(other.remove(QWebEngineScript()), False)
    self.assertAnswer(one.remove(QWebEngineScript()), False)
    self.assertAnswer(other.remove(QWebEngineScript()), False)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QWebEngineScriptCollection::clear()
    one.clear()
    other.clear()
