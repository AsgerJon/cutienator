"""
TestQRhiScissor asks each function of QRhiScissor what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QRhiScissor

from tests.charon_test import CharonTest


class TestQRhiScissor(CharonTest):
  """The functions of QRhiScissor."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRhiScissor()
    self.other = QRhiScissor()

  def test_set_scissor(self) -> None:
    """What 'setScissor' answers."""
    one, other = self.one, self.other
    #  void QRhiScissor::setScissor(int x, int y, int w, int h)
    one.setScissor(2, 3, 5, 7)
    other.setScissor(3, 5, 7, 2)

  def test_made(self) -> None:
    """What a new QRhiScissor answers."""
    one, other = self.one, self.other
    #  QRhiScissor::QRhiScissor()
    made = QRhiScissor()
    #  QRhiScissor::QRhiScissor(int x, int y, int w, int h)
    made = QRhiScissor(2, 3, 5, 7)
    made = QRhiScissor(3, 5, 7, 2)
    #  QRhiScissor::QRhiScissor(const QRhiScissor &other)
    made = QRhiScissor(other)
    made = QRhiScissor(one)
