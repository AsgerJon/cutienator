"""
TestQItemEditorFactory asks each function of QItemEditorFactory what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtWidgets import QApplication, QItemEditorFactory, QSpinBox
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQItemEditorFactory(CharonTest):
  """The functions of QItemEditorFactory."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QItemEditorFactory()
    self.other = QItemEditorFactory()

  def test_default_factory(self) -> None:
    """What 'defaultFactory' answers."""
    #  const QItemEditorFactory *QItemEditorFactory::defaultFactory()
    self.assertIsNotNone(QItemEditorFactory.defaultFactory())

  def test_create_editor(self) -> None:
    """What 'createEditor' answers."""
    one, other = self.one, self.other
    #  QWidget *QItemEditorFactory::createEditor(int userType, QWidget
    #      *parent) const
    parent = QWidget()
    self.assertIs(type(one.createEditor(2, parent)), QSpinBox)
    parent2 = QWidget()
    self.assertIs(type(other.createEditor(3, parent2)), QSpinBox)

  def test_value_property_name(self) -> None:
    """What 'valuePropertyName' answers."""
    one, other = self.one, self.other
    #  QByteArray QItemEditorFactory::valuePropertyName(int userType) const
    self.assertAnswer(one.valuePropertyName(2), QByteArray(b'value'))
    self.assertAnswer(other.valuePropertyName(3), QByteArray(b'value'))

  def test_made(self) -> None:
    """What a new QItemEditorFactory answers."""
    one, other = self.one, self.other
    #  QItemEditorFactory::QItemEditorFactory()
    made = QItemEditorFactory()
    #  QItemEditorFactory::QItemEditorFactory(const QItemEditorFactory
    #      &other)
    made = QItemEditorFactory(other)
    made = QItemEditorFactory(one)

class TestQItemEditorFactoryOfQt(TestQItemEditorFactory):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
