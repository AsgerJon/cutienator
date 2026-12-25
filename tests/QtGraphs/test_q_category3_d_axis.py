"""
TestQCategory3DAxis asks each function of QCategory3DAxis what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList
from cutienator.QtGraphs import QCategory3DAxis
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQCategory3DAxis(CharonTest):
  """The functions of QCategory3DAxis."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCategory3DAxis()
    self.other = QCategory3DAxis()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCategory3DAxis::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCategory3DAxis.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCategory3DAxis.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCategory3DAxis.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCategory3DAxis.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCategory3DAxis::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_labels(self) -> None:
    """What 'labels' answers."""
    one, other = self.one, self.other
    #  QStringList QCategory3DAxis::labels() const
    self.assertAnswer(one.labels(), QStringList([]))
    self.assertAnswer(other.labels(), QStringList([]))

  def test_set_labels(self) -> None:
    """What 'setLabels' answers."""
    one, other = self.one, self.other
    #  void QCategory3DAxis::setLabels(const QStringList &labels)
    one.setLabels(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.labels(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setLabels(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.labels(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_made(self) -> None:
    """What a new QCategory3DAxis answers."""
    #  QCategory3DAxis::QCategory3DAxis(QObject *parent)
    parent = QObject()
    made = QCategory3DAxis(parent)
    parent2 = QObject()
    made = QCategory3DAxis(parent2)
    made = QCategory3DAxis()

  def test_row_labels_changed(self) -> None:
    """What 'rowLabelsChanged' answers."""
    one, other = self.one, self.other
    #  void QCategory3DAxis::rowLabelsChanged()
    self.assertEmits(one.rowLabelsChanged, (), ())
    self.assertEmits(other.rowLabelsChanged, (), ())

  def test_column_labels_changed(self) -> None:
    """What 'columnLabelsChanged' answers."""
    one, other = self.one, self.other
    #  void QCategory3DAxis::columnLabelsChanged()
    self.assertEmits(one.columnLabelsChanged, (), ())
    self.assertEmits(other.columnLabelsChanged, (), ())
