"""
TestQIPv6Address asks each function of QIPv6Address what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QIPv6Address

from tests.charon_test import CharonTest


class TestQIPv6Address(CharonTest):
  """The functions of QIPv6Address."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QIPv6Address()
    self.other = QIPv6Address()

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  quint8 QIPv6Address::operator[](int index) const
    self.assertAnswer(one[2], 0)
    self.assertAnswer(other[3], 0)

  def test_made(self) -> None:
    """What a new QIPv6Address answers."""
    one, other = self.one, self.other
    #  QIPv6Address::QIPv6Address()
    made = QIPv6Address()
    #  QIPv6Address::QIPv6Address(const QIPv6Address &other)
    made = QIPv6Address(other)
    made = QIPv6Address(one)
