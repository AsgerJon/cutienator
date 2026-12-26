"""
TestQPlaceCategory asks each function of QPlaceCategory what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QLocation, QPlaceCategory, QPlaceIcon

from tests.charon_test import CharonTest


class TestQPlaceCategory(CharonTest):
  """The functions of QPlaceCategory."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceCategory()
    self.other = QPlaceCategory()

  def test_category_id(self) -> None:
    """What 'categoryId' answers."""
    one, other = self.one, self.other
    #  QString QPlaceCategory::categoryId() const
    self.assertAnswer(one.categoryId(), '')
    self.assertAnswer(other.categoryId(), '')

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QPlaceCategory::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_visibility(self) -> None:
    """What 'visibility' answers."""
    one, other = self.one, self.other
    #  QLocation::Visibility QPlaceCategory::visibility() const
    self.assertAnswer(
        one.visibility(), QLocation.Visibility.UnspecifiedVisibility)
    self.assertAnswer(
        other.visibility(), QLocation.Visibility.UnspecifiedVisibility)

  def test_icon(self) -> None:
    """What 'icon' answers."""
    one, other = self.one, self.other
    #  QPlaceIcon QPlaceCategory::icon() const
    given = one.icon()
    self.assertIs(type(given), QPlaceIcon)
    given = other.icon()
    self.assertIs(type(given), QPlaceIcon)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QPlaceCategory::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_set_category_id(self) -> None:
    """What 'setCategoryId' answers."""
    one, other = self.one, self.other
    #  void QPlaceCategory::setCategoryId(const QString &identifier)
    one.setCategoryId('Hello World')
    self.assertAnswer(one.categoryId(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setCategoryId('abcdefgh')
    self.assertAnswer(other.categoryId(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QPlaceCategory::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_visibility(self) -> None:
    """What 'setVisibility' answers."""
    one, other = self.one, self.other
    #  void QPlaceCategory::setVisibility(QLocation::Visibility visibility)
    one.setVisibility(QLocation.Visibility.DeviceVisibility)
    self.assertAnswer(
        one.visibility(), QLocation.Visibility.DeviceVisibility)
    self.assertAnswer(one.isEmpty(), False)
    other.setVisibility(QLocation.Visibility.PublicVisibility)
    self.assertAnswer(
        other.visibility(), QLocation.Visibility.PublicVisibility)
    self.assertAnswer(other.isEmpty(), False)

  def test_set_icon(self) -> None:
    """What 'setIcon' answers."""
    one, other = self.one, self.other
    #  void QPlaceCategory::setIcon(const QPlaceIcon &icon)
    one.setIcon(QPlaceIcon())
    other.setIcon(QPlaceIcon())

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPlaceCategory &lhs, const QPlaceCategory &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPlaceCategory(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPlaceCategory &lhs, const QPlaceCategory &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPlaceCategory(), False)

  def test_made(self) -> None:
    """What a new QPlaceCategory answers."""
    one, other = self.one, self.other
    #  QPlaceCategory::QPlaceCategory()
    made = QPlaceCategory()
    #  QPlaceCategory::QPlaceCategory(const QPlaceCategory &other)
    made = QPlaceCategory(other)
    made = QPlaceCategory(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPlaceCategory::swap(QPlaceCategory &other)
    one.swap(other)
    other.swap(one)
