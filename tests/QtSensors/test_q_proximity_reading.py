"""
TestQProximityReading asks each function of QProximityReading what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QProximityReading

from tests.charon_test import CharonTest


class TestQProximityReading(CharonTest):
  """The functions of QProximityReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QProximityReading()
    self.other = QProximityReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QProximityReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QProximityReading.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QProximityReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QProximityReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QProximityReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QProximityReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_close(self) -> None:
    """What 'close' answers."""
    one, other = self.one, self.other
    #  bool QProximityReading::close() const
    self.assertAnswer(one.close(), False)
    self.assertAnswer(other.close(), False)

  def test_set_close(self) -> None:
    """What 'setClose' answers."""
    one, other = self.one, self.other
    #  void QProximityReading::setClose(bool close)
    one.setClose(True)
    self.assertAnswer(one.close(), True)
    other.setClose(False)

  def test_made(self) -> None:
    """What a new QProximityReading answers."""
    #  QProximityReading::QProximityReading(QObject *parent)
    parent = QObject()
    made = QProximityReading(parent)
    parent2 = QObject()
    made = QProximityReading(parent2)
    made = QProximityReading()

class TestQProximityReadingOfQt(TestQProximityReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
