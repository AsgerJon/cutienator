"""
TestQAnalogAxisInput asks each function of QAnalogAxisInput what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QAnalogAxisInput
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAnalogAxisInput(CharonTest):
  """The functions of QAnalogAxisInput."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAnalogAxisInput()
    self.other = QAnalogAxisInput()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QAnalogAxisInput::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QAnalogAxisInput.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAnalogAxisInput.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAnalogAxisInput.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAnalogAxisInput.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QAnalogAxisInput::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_axis(self) -> None:
    """What 'axis' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QAnalogAxisInput::axis() const
    self.assertAnswer(one.axis(), -1)
    self.assertAnswer(other.axis(), -1)

  def test_set_axis(self) -> None:
    """What 'setAxis' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAnalogAxisInput::setAxis(int axis)
    one.setAxis(2)
    self.assertAnswer(one.axis(), 2)
    other.setAxis(3)
    self.assertAnswer(other.axis(), 3)

  def test_made(self) -> None:
    """What a new QAnalogAxisInput answers."""
    #  Qt3DInput::QAnalogAxisInput::QAnalogAxisInput(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QAnalogAxisInput(parent)
    parent2 = QNode()
    made = QAnalogAxisInput(parent2)
    made = QAnalogAxisInput()

  def test_axis_changed(self) -> None:
    """What 'axisChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAnalogAxisInput::axisChanged(int axis)
    self.assertEmits(one.axisChanged, (2,), (2,))
    self.assertEmits(other.axisChanged, (3,), (3,))
