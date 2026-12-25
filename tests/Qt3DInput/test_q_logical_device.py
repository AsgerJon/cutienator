"""
TestQLogicalDevice asks each function of QLogicalDevice what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DInput import QLogicalDevice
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
