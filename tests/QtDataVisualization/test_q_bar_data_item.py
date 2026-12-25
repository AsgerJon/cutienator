"""
TestQBarDataItem asks each function of QBarDataItem what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDataVisualization import QBarDataItem
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQBarDataItem(CharonTest):
  """The functions of QBarDataItem."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBarDataItem(1.5, 0.25)
    self.other = QBarDataItem()

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  float QBarDataItem::value() const
    self.assertAnswer(one.value(), 1.5)
    self.assertAnswer(other.value(), 0.0)

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  float QBarDataItem::rotation() const
    self.assertAnswer(one.rotation(), 0.25)
    self.assertAnswer(other.rotation(), 0.0)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QBarDataItem::setValue(float val)
    one.setValue(1.5)
    other.setValue(0.25)
    self.assertAnswer(other.value(), 0.25)

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void QBarDataItem::setRotation(float angle)
    one.setRotation(1.5)
    self.assertAnswer(one.rotation(), 1.5)
    other.setRotation(0.25)
    self.assertAnswer(other.rotation(), 0.25)

  def test_made(self) -> None:
    """What a new QBarDataItem answers."""
    one, other = self.one, self.other
    #  QBarDataItem::QBarDataItem()
    made = QBarDataItem()
    self.assertAnswer(made.value(), 0.0)
    self.assertAnswer(made.rotation(), 0.0)
    #  QBarDataItem::QBarDataItem(float value)
    made = QBarDataItem(1.5)
    self.assertAnswer(made.rotation(), 0.0)
    made = QBarDataItem(0.25)
    self.assertAnswer(made.value(), 0.25)
    self.assertAnswer(made.rotation(), 0.0)
    #  QBarDataItem::QBarDataItem(float value, float angle)
    made = QBarDataItem(1.5, 0.25)
    made = QBarDataItem(0.25, 3.0)
    self.assertAnswer(made.value(), 0.25)
    self.assertAnswer(made.rotation(), 3.0)
    #  QBarDataItem::QBarDataItem(const QBarDataItem &other)
    made = QBarDataItem(other)
    self.assertAnswer(made.value(), 0.0)
    self.assertAnswer(made.rotation(), 0.0)
    made = QBarDataItem(one)

  def test_create_extra_data(self) -> None:
    """What 'createExtraData' answers."""
    one, other = self.one, self.other
    #  void QBarDataItem::createExtraData()
    one.createExtraData()
    other.createExtraData()
