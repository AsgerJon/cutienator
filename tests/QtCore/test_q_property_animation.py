"""
TestQPropertyAnimation asks each function of QPropertyAnimation what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QPropertyAnimation

from tests.charon_test import CharonTest


class TestQPropertyAnimation(CharonTest):
  """The functions of QPropertyAnimation."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPropertyAnimation()
    self.other = QPropertyAnimation()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPropertyAnimation::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPropertyAnimation.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPropertyAnimation.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPropertyAnimation.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPropertyAnimation.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_property_name(self) -> None:
    """What 'propertyName' answers."""
    one, other = self.one, self.other
    #  QByteArray QPropertyAnimation::propertyName() const
    self.assertAnswer(one.propertyName(), QByteArray(b''))
    self.assertAnswer(other.propertyName(), QByteArray(b''))
