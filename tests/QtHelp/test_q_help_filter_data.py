"""
TestQHelpFilterData asks each function of QHelpFilterData what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QStringList, QVersionNumber
from cutienator.QtHelp import QHelpFilterData
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHelpFilterData(CharonTest):
  """The functions of QHelpFilterData."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHelpFilterData()
    self.other = QHelpFilterData()

  def test_components(self) -> None:
    """What 'components' answers."""
    one, other = self.one, self.other
    #  QStringList QHelpFilterData::components() const
    self.assertAnswer(one.components(), QStringList([]))
    self.assertAnswer(other.components(), QStringList([]))

  def test_versions(self) -> None:
    """What 'versions' answers."""
    one, other = self.one, self.other
    #  QList<QVersionNumber> QHelpFilterData::versions() const
    self.assertAnswer(one.versions(), QList[QVersionNumber]([]))
    self.assertAnswer(other.versions(), QList[QVersionNumber]([]))

  def test_set_components(self) -> None:
    """What 'setComponents' answers."""
    one, other = self.one, self.other
    #  void QHelpFilterData::setComponents(const QStringList &components)
    one.setComponents(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.components(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setComponents(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.components(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_versions(self) -> None:
    """What 'setVersions' answers."""
    one, other = self.one, self.other
    #  void QHelpFilterData::setVersions(const QList<QVersionNumber>
    #      &versions)
    one.setVersions(
        QList[QVersionNumber](
            [
                QVersionNumber(6, 12, 1),
                QVersionNumber(6, 2),
                QVersionNumber(7, 0, 3)]))
    self.assertAnswer(
        one.versions(),
        QList[QVersionNumber](
            [
                QVersionNumber([6, 12, 1]),
                QVersionNumber([6, 2]),
                QVersionNumber([7, 0, 3])]))
    other.setVersions(
        QList[QVersionNumber](
            [
                QVersionNumber(6, 2),
                QVersionNumber(7, 0, 3),
                QVersionNumber(6, 12, 1)]))
    self.assertAnswer(
        other.versions(),
        QList[QVersionNumber](
            [
                QVersionNumber([6, 2]),
                QVersionNumber([7, 0, 3]),
                QVersionNumber([6, 12, 1])]))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QHelpFilterData::operator==(const QHelpFilterData &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QHelpFilterData(), True)

  def test_made(self) -> None:
    """What a new QHelpFilterData answers."""
    one, other = self.one, self.other
    #  QHelpFilterData::QHelpFilterData()
    made = QHelpFilterData()
    #  QHelpFilterData::QHelpFilterData(const QHelpFilterData &other)
    made = QHelpFilterData(other)
    made = QHelpFilterData(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QHelpFilterData::swap(QHelpFilterData &other)
    one.swap(other)
    other.swap(one)
