"""
TestQSGMaterialType asks each function of QSGMaterialType what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QSGMaterialType

from tests.charon_test import CharonTest


class TestQSGMaterialType(CharonTest):
  """The functions of QSGMaterialType."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGMaterialType()
    self.other = QSGMaterialType()

  def test_made(self) -> None:
    """What a new QSGMaterialType answers."""
    one, other = self.one, self.other
    #  QSGMaterialType::QSGMaterialType()
    made = QSGMaterialType()
    #  QSGMaterialType::QSGMaterialType(const QSGMaterialType &other)
    made = QSGMaterialType(other)
    made = QSGMaterialType(one)
