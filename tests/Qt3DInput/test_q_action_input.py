"""
TestQActionInput asks each function of QActionInput what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QAbstractPhysicalDevice, QActionInput
from cutienator.QtCore import QList
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQActionInput(CharonTest):
  """The functions of QActionInput."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QActionInput()
    self.other = QActionInput()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QActionInput::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QActionInput.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QActionInput.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QActionInput.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QActionInput.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QActionInput::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source_device(self) -> None:
    """What 'sourceDevice' answers."""
    one, other = self.one, self.other
    #  QAbstractPhysicalDevice *Qt3DInput::QActionInput::sourceDevice() const
    self.assertIsNone(one.sourceDevice())
    self.assertIsNone(other.sourceDevice())

  def test_buttons(self) -> None:
    """What 'buttons' answers."""
    one, other = self.one, self.other
    #  QList<int> Qt3DInput::QActionInput::buttons() const
    self.assertAnswer(one.buttons(), QList[int]([]))
    self.assertAnswer(other.buttons(), QList[int]([]))

  def test_set_source_device(self) -> None:
    """What 'setSourceDevice' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QActionInput::setSourceDevice(QAbstractPhysicalDevice
    #      *sourceDevice)
    sourceDevice = QAbstractPhysicalDevice()
    one.setSourceDevice(sourceDevice)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    sourceDevice2 = QAbstractPhysicalDevice()
    other.setSourceDevice(sourceDevice2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_buttons(self) -> None:
    """What 'setButtons' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QActionInput::setButtons(const QList<int> &buttons)
    one.setButtons(QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(one.buttons(), QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.setButtons(QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(other.buttons(), QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_made(self) -> None:
    """What a new QActionInput answers."""
    #  Qt3DInput::QActionInput::QActionInput(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QActionInput(parent)
    parent2 = QNode()
    made = QActionInput(parent2)
    made = QActionInput()

  def test_source_device_changed(self) -> None:
    """What 'sourceDeviceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QActionInput::sourceDeviceChanged(
    #      QAbstractPhysicalDevice *sourceDevice)
    sourceDevice = QAbstractPhysicalDevice()
    self.assertEmits(
        one.sourceDeviceChanged, (sourceDevice,), (sourceDevice,))
    sourceDevice2 = QAbstractPhysicalDevice()
    self.assertEmits(
        other.sourceDeviceChanged, (sourceDevice2,), (sourceDevice2,))

  def test_buttons_changed(self) -> None:
    """What 'buttonsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QActionInput::buttonsChanged(const QList<int>
    #      &buttons)
    self.assertEmits(
        one.buttonsChanged,
        (QList[int]([2, 3, 5, 7, 2, 3, 5, 7]),),
        (QList[int]([2, 3, 5, 7, 2, 3, 5, 7]),))
    self.assertEmits(
        other.buttonsChanged,
        (QList[int]([3, 5, 7, 2, 3, 5, 7, 2]),),
        (QList[int]([3, 5, 7, 2, 3, 5, 7, 2]),))
