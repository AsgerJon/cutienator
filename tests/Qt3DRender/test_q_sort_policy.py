"""
TestQSortPolicy asks each function of QSortPolicy what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QSortPolicy
from cutienator.QtCore import QList
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSortPolicy(CharonTest):
  """The functions of QSortPolicy."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSortPolicy()
    self.other = QSortPolicy()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QSortPolicy::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QSortPolicy.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSortPolicy.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSortPolicy.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSortPolicy.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QSortPolicy::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_sort_types(self) -> None:
    """What 'sortTypes' answers."""
    one, other = self.one, self.other
    #  QList<SortType> Qt3DRender::QSortPolicy::sortTypes() const
    self.assertAnswer(one.sortTypes(), QList[QSortPolicy.SortType]([]))
    self.assertAnswer(other.sortTypes(), QList[QSortPolicy.SortType]([]))

  def test_sort_types_int(self) -> None:
    """What 'sortTypesInt' answers."""
    one, other = self.one, self.other
    #  QList<int> Qt3DRender::QSortPolicy::sortTypesInt() const
    self.assertAnswer(one.sortTypesInt(), QList[int]([]))
    self.assertAnswer(other.sortTypesInt(), QList[int]([]))

  def test_set_sort_types(self) -> None:
    """What 'setSortTypes' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSortPolicy::setSortTypes(const QList<int>
    #      &sortTypesInt)
    one.setSortTypes(QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        one.sortTypesInt(), QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.setSortTypes(QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(
        other.sortTypesInt(), QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_made(self) -> None:
    """What a new QSortPolicy answers."""
    #  Qt3DRender::QSortPolicy::QSortPolicy(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QSortPolicy(parent)
    parent2 = QNode()
    made = QSortPolicy(parent2)
    made = QSortPolicy()

  def test_sort_types_changed(self) -> None:
    """What 'sortTypesChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSortPolicy::sortTypesChanged(const QList<int>
    #      &sortTypes)
    self.assertEmits(
        one.sortTypesChanged[QList[int]],
        (QList[int]([2, 3, 5, 7, 2, 3, 5, 7]),),
        (QList[int]([2, 3, 5, 7, 2, 3, 5, 7]),))
    self.assertEmits(
        other.sortTypesChanged[QList[int]],
        (QList[int]([3, 5, 7, 2, 3, 5, 7, 2]),),
        (QList[int]([3, 5, 7, 2, 3, 5, 7, 2]),))
