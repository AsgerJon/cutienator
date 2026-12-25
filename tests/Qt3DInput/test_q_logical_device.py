"""
TestQLogicalDevice asks each function of QLogicalDevice what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QAxis, QLogicalDevice
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQLogicalDevice(CharonTest):
  """The functions of QLogicalDevice."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLogicalDevice()
    self.other = QLogicalDevice()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QLogicalDevice::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QLogicalDevice.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QLogicalDevice.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLogicalDevice.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QLogicalDevice.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QLogicalDevice::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_actions(self) -> None:
    """What 'actions' answers."""
    one, other = self.one, self.other
    #  QList<QAction *> Qt3DInput::QLogicalDevice::actions() const
    self.assertEqual(len(one.actions()), 0)
    self.assertEqual(len(other.actions()), 0)

  def test_axes(self) -> None:
    """What 'axes' answers."""
    one, other = self.one, self.other
    #  QList<QAxis *> Qt3DInput::QLogicalDevice::axes() const
    self.assertEqual(len(one.axes()), 0)
    self.assertEqual(len(other.axes()), 0)

  def test_made(self) -> None:
    """What a new QLogicalDevice answers."""
    #  Qt3DInput::QLogicalDevice::QLogicalDevice(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QLogicalDevice(parent)
    parent2 = QNode()
    made = QLogicalDevice(parent2)
    made = QLogicalDevice()

  def test_add_axis(self) -> None:
    """What 'addAxis' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QLogicalDevice::addAxis(QAxis *axis)
    axis = QAxis()
    one.addAxis(axis)
    self.assertEqual(len(one.axes()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    axis2 = QAxis()
    other.addAxis(axis2)
    self.assertEqual(len(other.axes()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_axis(self) -> None:
    """What 'removeAxis' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QLogicalDevice::removeAxis(QAxis *axis)
    axis = QAxis()
    one.removeAxis(axis)
    axis2 = QAxis()
    other.removeAxis(axis2)
