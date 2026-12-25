"""
TestQKeyboardDevice asks each function of QKeyboardDevice what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QKeyboardDevice, QKeyboardHandler
from cutienator.QtCore import QStringList
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQKeyboardDevice(CharonTest):
  """The functions of QKeyboardDevice."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QKeyboardDevice()
    self.other = QKeyboardDevice()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QKeyboardDevice::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QKeyboardDevice.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QKeyboardDevice.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QKeyboardDevice.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QKeyboardDevice.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QKeyboardDevice::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_active_input(self) -> None:
    """What 'activeInput' answers."""
    one, other = self.one, self.other
    #  QKeyboardHandler *Qt3DInput::QKeyboardDevice::activeInput() const
    self.assertIsNone(one.activeInput())
    self.assertIsNone(other.activeInput())

  def test_axis_count(self) -> None:
    """What 'axisCount' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QKeyboardDevice::axisCount() const
    self.assertAnswer(one.axisCount(), 0)
    self.assertAnswer(other.axisCount(), 0)

  def test_button_count(self) -> None:
    """What 'buttonCount' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QKeyboardDevice::buttonCount() const
    self.assertAnswer(one.buttonCount(), 145)
    self.assertAnswer(other.buttonCount(), 145)

  def test_axis_names(self) -> None:
    """What 'axisNames' answers."""
    one, other = self.one, self.other
    #  QStringList Qt3DInput::QKeyboardDevice::axisNames() const
    self.assertAnswer(one.axisNames(), QStringList([]))
    self.assertAnswer(other.axisNames(), QStringList([]))

  def test_axis_identifier(self) -> None:
    """What 'axisIdentifier' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QKeyboardDevice::axisIdentifier(const QString &name)
    #      const
    self.assertAnswer(one.axisIdentifier('Hello World'), 0)
    self.assertAnswer(other.axisIdentifier('abcdefgh'), 0)

  def test_button_identifier(self) -> None:
    """What 'buttonIdentifier' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QKeyboardDevice::buttonIdentifier(const QString &name)
    #      const
    self.assertAnswer(one.buttonIdentifier('Hello World'), 0)
    self.assertAnswer(other.buttonIdentifier('abcdefgh'), 0)

  def test_made(self) -> None:
    """What a new QKeyboardDevice answers."""
    #  Qt3DInput::QKeyboardDevice::QKeyboardDevice(QNode *parent)
    parent = QNode()
    made = QKeyboardDevice(parent)
    parent2 = QNode()
    made = QKeyboardDevice(parent2)
    made = QKeyboardDevice()

  def test_active_input_changed(self) -> None:
    """What 'activeInputChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardDevice::activeInputChanged(QKeyboardHandler
    #      *activeInput)
    activeInput = QKeyboardHandler()
    self.assertEmits(one.activeInputChanged, (activeInput,), (activeInput,))
    activeInput2 = QKeyboardHandler()
    self.assertEmits(
        other.activeInputChanged, (activeInput2,), (activeInput2,))
