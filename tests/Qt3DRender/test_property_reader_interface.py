"""
TestPropertyReaderInterface asks each function of PropertyReaderInterface
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import PropertyReaderInterface, QShaderData
from cutienator.QtCore import QVariant
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestPropertyReaderInterface(CharonTest):
  """The functions of PropertyReaderInterface."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QShaderData()
    otherHolder = self.otherHolder = QShaderData()
    self.one = oneHolder.propertyReader()
    self.other = otherHolder.propertyReader()

  def test_read_property(self) -> None:
    """What 'readProperty' answers."""
    one, other = self.one, self.other
    #  QVariant Qt3DRender::PropertyReaderInterface::readProperty(const
    #      QVariant &v)
    self.assertAnswer(one.readProperty(QVariant(5)), QVariant(5))
    self.assertAnswer(other.readProperty(QVariant('12')), QVariant('12'))
