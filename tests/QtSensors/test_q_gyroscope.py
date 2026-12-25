"""
TestQGyroscope asks each function of QGyroscope what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QGyroscope

from tests.charon_test import CharonTest


class TestQGyroscope(CharonTest):
  """The functions of QGyroscope."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGyroscope()
    self.other = QGyroscope()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGyroscope::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGyroscope.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QGyroscope.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGyroscope.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGyroscope.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGyroscope::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_reading(self) -> None:
    """What 'reading' answers."""
    one, other = self.one, self.other
    #  QGyroscopeReading *QGyroscope::reading() const
    self.assertIsNone(one.reading())
    self.assertIsNone(other.reading())

  def test_made(self) -> None:
    """What a new QGyroscope answers."""
    #  QGyroscope::QGyroscope(QObject *parent)
    parent = QObject()
    made = QGyroscope(parent)
    parent2 = QObject()
    made = QGyroscope(parent2)
    made = QGyroscope()
