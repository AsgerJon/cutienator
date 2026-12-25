"""
TestQTapSensor asks each function of QTapSensor what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QTapSensor

from tests.charon_test import CharonTest


class TestQTapSensor(CharonTest):
  """The functions of QTapSensor."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTapSensor()
    self.other = QTapSensor()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTapSensor::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTapSensor.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTapSensor.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTapSensor.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTapSensor.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTapSensor::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_reading(self) -> None:
    """What 'reading' answers."""
    one, other = self.one, self.other
    #  QTapReading *QTapSensor::reading() const
    self.assertIsNone(one.reading())
    self.assertIsNone(other.reading())

  def test_return_double_tap_events(self) -> None:
    """What 'returnDoubleTapEvents' answers."""
    one, other = self.one, self.other
    #  bool QTapSensor::returnDoubleTapEvents() const
    self.assertAnswer(one.returnDoubleTapEvents(), True)
    self.assertAnswer(other.returnDoubleTapEvents(), True)

  def test_set_return_double_tap_events(self) -> None:
    """What 'setReturnDoubleTapEvents' answers."""
    one, other = self.one, self.other
    #  void QTapSensor::setReturnDoubleTapEvents(bool returnDoubleTapEvents)
    one.setReturnDoubleTapEvents(True)
    other.setReturnDoubleTapEvents(False)
    self.assertAnswer(other.returnDoubleTapEvents(), False)

  def test_made(self) -> None:
    """What a new QTapSensor answers."""
    #  QTapSensor::QTapSensor(QObject *parent)
    parent = QObject()
    made = QTapSensor(parent)
    parent2 = QObject()
    made = QTapSensor(parent2)
    made = QTapSensor()

  def test_return_double_tap_events_changed(self) -> None:
    """What 'returnDoubleTapEventsChanged' answers."""
    one, other = self.one, self.other
    #  void QTapSensor::returnDoubleTapEventsChanged(bool
    #      returnDoubleTapEvents)
    self.assertEmits(one.returnDoubleTapEventsChanged, (True,), (True,))
    self.assertEmits(other.returnDoubleTapEventsChanged, (False,), (False,))
