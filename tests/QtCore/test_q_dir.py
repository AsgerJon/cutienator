"""
TestQDir asks each function of QDir what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDir, QStringList

from tests.charon_test import CharonTest


class TestQDir(CharonTest):
  """The functions of QDir."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDir('a/b')
    self.other = QDir('c')

  def test_path(self) -> None:
    """What 'path' answers."""
    one, other = self.one, self.other
    #  QString QDir::path() const
    self.assertAnswer(one.path(), 'a/b')
    self.assertAnswer(other.path(), 'c')

  def test_name_filters(self) -> None:
    """What 'nameFilters' answers."""
    one, other = self.one, self.other
    #  QStringList QDir::nameFilters() const
    self.assertAnswer(one.nameFilters(), QStringList(['*']))
    self.assertAnswer(other.nameFilters(), QStringList(['*']))

  def test_filter(self) -> None:
    """What 'filter' answers."""
    one, other = self.one, self.other
    #  Filters QDir::filter() const
    self.assertAnswer(one.filter(), QDir.Filters.AllEntries)
    self.assertAnswer(other.filter(), QDir.Filters.AllEntries)

  def test_sorting(self) -> None:
    """What 'sorting' answers."""
    one, other = self.one, self.other
    #  SortFlags QDir::sorting() const
    self.assertAnswer(one.sorting(), QDir.SortFlags.IgnoreCase)
    self.assertAnswer(other.sorting(), QDir.SortFlags.IgnoreCase)

  def test_set_path(self) -> None:
    """What 'setPath' answers."""
    one, other = self.one, self.other
    #  void QDir::setPath(const QString &path)
    one.setPath('Hello World')
    self.assertAnswer(one.path(), 'Hello World')
    other.setPath('abcdefgh')
    self.assertAnswer(other.path(), 'abcdefgh')

  def test_set_name_filters(self) -> None:
    """What 'setNameFilters' answers."""
    one, other = self.one, self.other
    #  void QDir::setNameFilters(const QStringList &nameFilters)
    one.setNameFilters(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.nameFilters(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setNameFilters(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.nameFilters(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_filter(self) -> None:
    """What 'setFilter' answers."""
    one, other = self.one, self.other
    #  void QDir::setFilter(Filters filter)
    one.setFilter(QDir.Filters.Dirs)
    self.assertAnswer(one.filter(), QDir.Filters.Dirs)
    other.setFilter(QDir.Filters.NoFilter)
    self.assertAnswer(other.filter(), QDir.Filters.NoFilter)

  def test_set_sorting(self) -> None:
    """What 'setSorting' answers."""
    one, other = self.one, self.other
    #  void QDir::setSorting(SortFlags sort)
    one.setSorting(QDir.SortFlags.Time)
    self.assertAnswer(one.sorting(), QDir.SortFlags.Time)
    other.setSorting(QDir.SortFlags.NoSort)
    self.assertAnswer(other.sorting(), QDir.SortFlags.NoSort)

  def test_made(self) -> None:
    """What a new QDir answers."""
    one, other = self.one, self.other
    #  QDir::QDir(const QDir &a0)
    made = QDir(other)
    self.assertAnswer(made.path(), 'c')
    made = QDir(one)
    #  QDir::QDir(const QString &path)
    made = QDir('Hello World')
    self.assertAnswer(made.path(), 'Hello World')
    made = QDir('abcdefgh')
    self.assertAnswer(made.path(), 'abcdefgh')
    made = QDir()
    self.assertAnswer(made.path(), '.')
    #  QDir::QDir(const QString &path, const QString &nameFilter, SortFlags
    #      sort, Filters filter)
    made = QDir(
        'Hello World', 'abcdefgh', QDir.SortFlags.Time, QDir.Filters.Dirs)
    self.assertAnswer(made.path(), 'Hello World')
    self.assertAnswer(made.nameFilters(), QStringList(['abcdefgh']))
    self.assertAnswer(made.filter(), QDir.Filters.Dirs)
    self.assertAnswer(made.sorting(), QDir.SortFlags.Time)
    made = QDir(
        'abcdefgh', 'x=1; y=2', QDir.SortFlags.NoSort, QDir.Filters.NoFilter)
    self.assertAnswer(made.path(), 'abcdefgh')
    self.assertAnswer(made.nameFilters(), QStringList(['x=1', 'y=2']))
    self.assertAnswer(made.filter(), QDir.Filters.NoFilter)
    self.assertAnswer(made.sorting(), QDir.SortFlags.NoSort)
    made = QDir('Hello World', 'abcdefgh')
    self.assertAnswer(made.path(), 'Hello World')
    self.assertAnswer(made.nameFilters(), QStringList(['abcdefgh']))
    made = QDir('Hello World', 'abcdefgh', QDir.SortFlags.Time)
    self.assertAnswer(made.path(), 'Hello World')
    self.assertAnswer(made.nameFilters(), QStringList(['abcdefgh']))
    self.assertAnswer(made.sorting(), QDir.SortFlags.Time)
