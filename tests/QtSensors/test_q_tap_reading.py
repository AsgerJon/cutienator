"""
TestQTapReading asks each function of QTapReading what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QTapReading

from tests.charon_test import CharonTest


class TestQTapReading(CharonTest):
  """The functions of QTapReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTapReading()
    self.other = QTapReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTapReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTapReading.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTapReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTapReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTapReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTapReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_tap_direction(self) -> None:
    """What 'tapDirection' answers."""
    one, other = self.one, self.other
    #  TapDirection QTapReading::tapDirection() const
    self.assertAnswer(one.tapDirection(), QTapReading.TapDirection.Undefined)
    self.assertAnswer(
        other.tapDirection(), QTapReading.TapDirection.Undefined)

  def test_is_double_tap(self) -> None:
    """What 'isDoubleTap' answers."""
    one, other = self.one, self.other
    #  bool QTapReading::isDoubleTap() const
    self.assertAnswer(one.isDoubleTap(), False)
    self.assertAnswer(other.isDoubleTap(), False)

  def test_set_tap_direction(self) -> None:
    """What 'setTapDirection' answers."""
    one, other = self.one, self.other
    #  void QTapReading::setTapDirection(TapDirection tapDirection)
    one.setTapDirection(QTapReading.TapDirection.X)
    other.setTapDirection(QTapReading.TapDirection.Z_Both)
    self.assertAnswer(other.tapDirection(), QTapReading.TapDirection.Z_Both)

  def test_set_double_tap(self) -> None:
    """What 'setDoubleTap' answers."""
    one, other = self.one, self.other
    #  void QTapReading::setDoubleTap(bool doubleTap)
    one.setDoubleTap(True)
    self.assertAnswer(one.isDoubleTap(), True)
    other.setDoubleTap(False)

  def test_made(self) -> None:
    """What a new QTapReading answers."""
    #  QTapReading::QTapReading(QObject *parent)
    parent = QObject()
    made = QTapReading(parent)
    parent2 = QObject()
    made = QTapReading(parent2)
    made = QTapReading()

class TestQTapReadingOfQt(TestQTapReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
