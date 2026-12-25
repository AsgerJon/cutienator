"""
TestQButtonAxisInput asks each function of QButtonAxisInput what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QButtonAxisInput
from cutienator.QtCore import QList
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQButtonAxisInput(CharonTest):
  """The functions of QButtonAxisInput."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QButtonAxisInput()
    self.other = QButtonAxisInput()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QButtonAxisInput::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QButtonAxisInput.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QButtonAxisInput.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QButtonAxisInput.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QButtonAxisInput.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QButtonAxisInput::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_scale(self) -> None:
    """What 'scale' answers."""
    one, other = self.one, self.other
    #  float Qt3DInput::QButtonAxisInput::scale() const
    self.assertAnswer(one.scale(), 1.0)
    self.assertAnswer(other.scale(), 1.0)

  def test_buttons(self) -> None:
    """What 'buttons' answers."""
    one, other = self.one, self.other
    #  QList<int> Qt3DInput::QButtonAxisInput::buttons() const
    self.assertAnswer(one.buttons(), QList[int]([]))
    self.assertAnswer(other.buttons(), QList[int]([]))

  def test_acceleration(self) -> None:
    """What 'acceleration' answers."""
    one, other = self.one, self.other
    #  float Qt3DInput::QButtonAxisInput::acceleration() const
    self.assertAnswer(one.acceleration(), -1.0)
    self.assertAnswer(other.acceleration(), -1.0)

  def test_deceleration(self) -> None:
    """What 'deceleration' answers."""
    one, other = self.one, self.other
    #  float Qt3DInput::QButtonAxisInput::deceleration() const
    self.assertAnswer(one.deceleration(), -1.0)
    self.assertAnswer(other.deceleration(), -1.0)

  def test_set_scale(self) -> None:
    """What 'setScale' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QButtonAxisInput::setScale(float scale)
    one.setScale(1.5)
    self.assertAnswer(one.scale(), 1.5)
    other.setScale(0.25)
    self.assertAnswer(other.scale(), 0.25)

  def test_set_buttons(self) -> None:
    """What 'setButtons' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QButtonAxisInput::setButtons(const QList<int>
    #      &buttons)
    one.setButtons(QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(one.buttons(), QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.setButtons(QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(other.buttons(), QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_set_acceleration(self) -> None:
    """What 'setAcceleration' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QButtonAxisInput::setAcceleration(float acceleration)
    one.setAcceleration(1.5)
    self.assertAnswer(one.acceleration(), 1.5)
    other.setAcceleration(0.25)
    self.assertAnswer(other.acceleration(), 0.25)

  def test_set_deceleration(self) -> None:
    """What 'setDeceleration' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QButtonAxisInput::setDeceleration(float deceleration)
    one.setDeceleration(1.5)
    self.assertAnswer(one.deceleration(), 1.5)
    other.setDeceleration(0.25)
    self.assertAnswer(other.deceleration(), 0.25)

  def test_made(self) -> None:
    """What a new QButtonAxisInput answers."""
    #  Qt3DInput::QButtonAxisInput::QButtonAxisInput(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QButtonAxisInput(parent)
    parent2 = QNode()
    made = QButtonAxisInput(parent2)
    made = QButtonAxisInput()

  def test_scale_changed(self) -> None:
    """What 'scaleChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QButtonAxisInput::scaleChanged(float scale)
    self.assertEmits(one.scaleChanged, (1.5,), (1.5,))
    self.assertEmits(other.scaleChanged, (0.25,), (0.25,))

  def test_buttons_changed(self) -> None:
    """What 'buttonsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QButtonAxisInput::buttonsChanged(const QList<int>
    #      &buttons)
    self.assertEmits(
        one.buttonsChanged,
        (QList[int]([2, 3, 5, 7, 2, 3, 5, 7]),),
        (QList[int]([2, 3, 5, 7, 2, 3, 5, 7]),))
    self.assertEmits(
        other.buttonsChanged,
        (QList[int]([3, 5, 7, 2, 3, 5, 7, 2]),),
        (QList[int]([3, 5, 7, 2, 3, 5, 7, 2]),))

  def test_acceleration_changed(self) -> None:
    """What 'accelerationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QButtonAxisInput::accelerationChanged(float
    #      acceleration)
    self.assertEmits(one.accelerationChanged, (1.5,), (1.5,))
    self.assertEmits(other.accelerationChanged, (0.25,), (0.25,))

  def test_deceleration_changed(self) -> None:
    """What 'decelerationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QButtonAxisInput::decelerationChanged(float
    #      deceleration)
    self.assertEmits(one.decelerationChanged, (1.5,), (1.5,))
    self.assertEmits(other.decelerationChanged, (0.25,), (0.25,))
