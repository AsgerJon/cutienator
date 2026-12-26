"""
TestQOpcUaX509Extension asks each function of QOpcUaX509Extension what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaX509Extension

from tests.charon_test import CharonTest


class TestQOpcUaX509Extension(CharonTest):
  """The functions of QOpcUaX509Extension."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaX509Extension()
    self.other = QOpcUaX509Extension()

  def test_critical(self) -> None:
    """What 'critical' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaX509Extension::critical() const
    self.assertAnswer(one.critical(), False)
    self.assertAnswer(other.critical(), False)

  def test_set_critical(self) -> None:
    """What 'setCritical' answers."""
    one, other = self.one, self.other
    #  void QOpcUaX509Extension::setCritical(bool critical)
    one.setCritical(True)
    self.assertAnswer(one.critical(), True)
    other.setCritical(False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaX509Extension::operator==(const QOpcUaX509Extension &rhs)
    #      const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaX509Extension(), True)

  def test_made(self) -> None:
    """What a new QOpcUaX509Extension answers."""
    one, other = self.one, self.other
    #  QOpcUaX509Extension::QOpcUaX509Extension()
    made = QOpcUaX509Extension()
    #  QOpcUaX509Extension::QOpcUaX509Extension(const QOpcUaX509Extension
    #      &a0)
    made = QOpcUaX509Extension(other)
    made = QOpcUaX509Extension(one)
