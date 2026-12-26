"""
TestQAccessibleWidgetV2 asks each function of QAccessibleWidgetV2 what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtGui import QAccessible
from cutienator.QtWidgets import QAccessibleWidgetV2, QApplication, QWidget

from tests.charon_test import CharonTest


class TestQAccessibleWidgetV2(CharonTest):
  """The functions of QAccessibleWidgetV2."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccessibleWidgetV2(QWidget())
    self.other = QAccessibleWidgetV2(QWidget())

  def test_attribute_value(self) -> None:
    """What 'attributeValue' answers."""
    one, other = self.one, self.other
    #  QVariant QAccessibleWidgetV2::attributeValue(QAccessible::Attribute
    #      key) const
    self.assertAnswer(
        one.attributeValue(QAccessible.Attribute.Level), QVariant())
    self.assertAnswer(
        other.attributeValue(QAccessible.Attribute.Orientation), QVariant())

  def test_made(self) -> None:
    """What a new QAccessibleWidgetV2 answers."""
    #  QAccessibleWidgetV2::QAccessibleWidgetV2(QWidget *object,
    #      QAccessible::Role role)
    object5 = QWidget()
    made = QAccessibleWidgetV2(object5, QAccessible.Role.TitleBar)
    object6 = QWidget()
    made = QAccessibleWidgetV2(object6, QAccessible.Role.UserRole)
    object7 = QWidget()
    made = QAccessibleWidgetV2(object7)
    #  QAccessibleWidgetV2::QAccessibleWidgetV2(QWidget *object,
    #      QAccessible::Role role, const QString &name)
    object8 = QWidget()
    made = QAccessibleWidgetV2(
        object8, QAccessible.Role.TitleBar, 'Hello World')
    object9 = QWidget()
    made = QAccessibleWidgetV2(
        object9, QAccessible.Role.UserRole, 'abcdefgh')

  def test_interface_cast(self) -> None:
    """What 'interface_cast' answers."""
    one, other = self.one, self.other
    #  void *QAccessibleWidgetV2::interface_cast(QAccessible::InterfaceType
    #      t)
    one.interface_cast(QAccessible.InterfaceType.EditableTextInterface)
    other.interface_cast(QAccessible.InterfaceType.ViewportInterface)

class TestQAccessibleWidgetV2OfQt(TestQAccessibleWidgetV2):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
