"""
TestQPlaceContent asks each function of QPlaceContent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceContent, QPlaceSupplier, QPlaceUser

from tests.charon_test import CharonTest


class TestQPlaceContent(CharonTest):
  """The functions of QPlaceContent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceContent(QPlaceContent.Type.ImageType)
    self.other = QPlaceContent()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QPlaceContent::Type QPlaceContent::type() const
    self.assertAnswer(one.type(), QPlaceContent.Type.ImageType)
    self.assertAnswer(other.type(), QPlaceContent.Type.NoType)

  def test_data_tags(self) -> None:
    """What 'dataTags' answers."""
    one, other = self.one, self.other
    #  QList<DataTag> QPlaceContent::dataTags() const
    self.assertAnswer(one.dataTags(), QList[QPlaceContent.DataTag]([]))
    self.assertAnswer(other.dataTags(), QList[QPlaceContent.DataTag]([]))

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QPlaceContent::value(DataTag tag) const
    self.assertAnswer(
        one.value(QPlaceContent.DataTag.ContentUser), QVariant())
    self.assertAnswer(
        other.value(QPlaceContent.DataTag.CustomDataTag), QVariant())

  def test_supplier(self) -> None:
    """What 'supplier' answers."""
    one, other = self.one, self.other
    #  QPlaceSupplier QPlaceContent::supplier() const
    given = one.supplier()
    self.assertIs(type(given), QPlaceSupplier)
    given = other.supplier()
    self.assertIs(type(given), QPlaceSupplier)

  def test_user(self) -> None:
    """What 'user' answers."""
    one, other = self.one, self.other
    #  QPlaceUser QPlaceContent::user() const
    given = one.user()
    self.assertIs(type(given), QPlaceUser)
    given = other.user()
    self.assertIs(type(given), QPlaceUser)

  def test_attribution(self) -> None:
    """What 'attribution' answers."""
    one, other = self.one, self.other
    #  QString QPlaceContent::attribution() const
    self.assertAnswer(one.attribution(), '')
    self.assertAnswer(other.attribution(), '')

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QPlaceContent::setValue(DataTag tag, const QVariant &a1)
    one.setValue(QPlaceContent.DataTag.ContentUser, QVariant(5))
    other.setValue(QPlaceContent.DataTag.CustomDataTag, QVariant('12'))

  def test_set_supplier(self) -> None:
    """What 'setSupplier' answers."""
    one, other = self.one, self.other
    #  void QPlaceContent::setSupplier(const QPlaceSupplier &supplier)
    one.setSupplier(QPlaceSupplier())
    other.setSupplier(QPlaceSupplier())

  def test_set_user(self) -> None:
    """What 'setUser' answers."""
    one, other = self.one, self.other
    #  void QPlaceContent::setUser(const QPlaceUser &user)
    one.setUser(QPlaceUser())
    other.setUser(QPlaceUser())

  def test_set_attribution(self) -> None:
    """What 'setAttribution' answers."""
    one, other = self.one, self.other
    #  void QPlaceContent::setAttribution(const QString &attribution)
    one.setAttribution('Hello World')
    self.assertAnswer(one.attribution(), 'Hello World')
    other.setAttribution('abcdefgh')
    self.assertAnswer(other.attribution(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QPlaceContent::operator==(const QPlaceContent &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QPlaceContent(QPlaceContent.Type.ImageType), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QPlaceContent::operator!=(const QPlaceContent &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QPlaceContent(QPlaceContent.Type.ImageType), True)

  def test_made(self) -> None:
    """What a new QPlaceContent answers."""
    one, other = self.one, self.other
    #  QPlaceContent::QPlaceContent(Type type)
    made = QPlaceContent(QPlaceContent.Type.ImageType)
    made = QPlaceContent(QPlaceContent.Type.CustomType)
    self.assertAnswer(made.type(), QPlaceContent.Type.CustomType)
    made = QPlaceContent()
    self.assertAnswer(made.type(), QPlaceContent.Type.NoType)
    #  QPlaceContent::QPlaceContent(const QPlaceContent &other)
    made = QPlaceContent(other)
    self.assertAnswer(made.type(), QPlaceContent.Type.NoType)
    made = QPlaceContent(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPlaceContent::swap(QPlaceContent &other)
    one.swap(other)
    self.assertAnswer(one.type(), QPlaceContent.Type.NoType)
    other.swap(one)

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QPlaceContent::detach()
    one.detach()
    other.detach()
