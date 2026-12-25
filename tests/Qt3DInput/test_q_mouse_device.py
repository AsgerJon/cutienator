"""
TestQMouseDevice asks each function of QMouseDevice what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QMouseDevice
from cutienator.QtCore import QStringList
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQMouseDevice(CharonTest):
  """The functions of QMouseDevice."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMouseDevice()
    self.other = QMouseDevice()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QMouseDevice::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QMouseDevice.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QMouseDevice.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMouseDevice.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMouseDevice.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QMouseDevice::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_axis_count(self) -> None:
    """What 'axisCount' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QMouseDevice::axisCount() const
    self.assertAnswer(one.axisCount(), 4)
    self.assertAnswer(other.axisCount(), 4)

  def test_button_count(self) -> None:
    """What 'buttonCount' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QMouseDevice::buttonCount() const
    self.assertAnswer(one.buttonCount(), 3)
    self.assertAnswer(other.buttonCount(), 3)

  def test_axis_names(self) -> None:
    """What 'axisNames' answers."""
    one, other = self.one, self.other
    #  QStringList Qt3DInput::QMouseDevice::axisNames() const
    self.assertAnswer(
        one.axisNames(), QStringList(['X', 'Y', 'WheelX', 'WheelY']))
    self.assertAnswer(
        other.axisNames(), QStringList(['X', 'Y', 'WheelX', 'WheelY']))

  def test_button_names(self) -> None:
    """What 'buttonNames' answers."""
    one, other = self.one, self.other
    #  QStringList Qt3DInput::QMouseDevice::buttonNames() const
    self.assertAnswer(
        one.buttonNames(), QStringList(['Left', 'Right', 'Center']))
    self.assertAnswer(
        other.buttonNames(), QStringList(['Left', 'Right', 'Center']))

  def test_axis_identifier(self) -> None:
    """What 'axisIdentifier' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QMouseDevice::axisIdentifier(const QString &name) const
    self.assertAnswer(one.axisIdentifier('Hello World'), -1)
    self.assertAnswer(other.axisIdentifier('abcdefgh'), -1)

  def test_button_identifier(self) -> None:
    """What 'buttonIdentifier' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QMouseDevice::buttonIdentifier(const QString &name)
    #      const
    self.assertAnswer(one.buttonIdentifier('Hello World'), -1)
    self.assertAnswer(other.buttonIdentifier('abcdefgh'), -1)

  def test_sensitivity(self) -> None:
    """What 'sensitivity' answers."""
    one, other = self.one, self.other
    #  float Qt3DInput::QMouseDevice::sensitivity() const
    self.assertAnswer(one.sensitivity(), 0.10000000149011612)
    self.assertAnswer(other.sensitivity(), 0.10000000149011612)

  def test_update_axes_continuously(self) -> None:
    """What 'updateAxesContinuously' answers."""
    one, other = self.one, self.other
    #  bool Qt3DInput::QMouseDevice::updateAxesContinuously() const
    self.assertAnswer(one.updateAxesContinuously(), False)
    self.assertAnswer(other.updateAxesContinuously(), False)

  def test_set_sensitivity(self) -> None:
    """What 'setSensitivity' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QMouseDevice::setSensitivity(float value)
    one.setSensitivity(1.5)
    self.assertAnswer(one.sensitivity(), 1.5)
    other.setSensitivity(0.25)
    self.assertAnswer(other.sensitivity(), 0.25)

  def test_set_update_axes_continuously(self) -> None:
    """What 'setUpdateAxesContinuously' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QMouseDevice::setUpdateAxesContinuously(bool
    #      updateAxesContinuously)
    one.setUpdateAxesContinuously(True)
    self.assertAnswer(one.updateAxesContinuously(), True)
    other.setUpdateAxesContinuously(False)

  def test_made(self) -> None:
    """What a new QMouseDevice answers."""
    #  Qt3DInput::QMouseDevice::QMouseDevice(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QMouseDevice(parent)
    parent2 = QNode()
    made = QMouseDevice(parent2)
    made = QMouseDevice()

  def test_sensitivity_changed(self) -> None:
    """What 'sensitivityChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QMouseDevice::sensitivityChanged(float value)
    self.assertEmits(one.sensitivityChanged, (1.5,), (1.5,))
    self.assertEmits(other.sensitivityChanged, (0.25,), (0.25,))

  def test_update_axes_continuously_changed(self) -> None:
    """What 'updateAxesContinuouslyChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QMouseDevice::updateAxesContinuouslyChanged(bool
    #      updateAxesContinuously)
    self.assertEmits(one.updateAxesContinuouslyChanged, (True,), (True,))
    self.assertEmits(other.updateAxesContinuouslyChanged, (False,), (False,))
