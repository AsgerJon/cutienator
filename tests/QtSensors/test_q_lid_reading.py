"""
TestQLidReading asks each function of QLidReading what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QLidReading

from tests.charon_test import CharonTest


class TestQLidReading(CharonTest):
  """The functions of QLidReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLidReading()
    self.other = QLidReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QLidReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QLidReading.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QLidReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLidReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QLidReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QLidReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_back_lid_closed(self) -> None:
    """What 'backLidClosed' answers."""
    one, other = self.one, self.other
    #  bool QLidReading::backLidClosed() const
    self.assertAnswer(one.backLidClosed(), False)
    self.assertAnswer(other.backLidClosed(), False)

  def test_front_lid_closed(self) -> None:
    """What 'frontLidClosed' answers."""
    one, other = self.one, self.other
    #  bool QLidReading::frontLidClosed() const
    self.assertAnswer(one.frontLidClosed(), False)
    self.assertAnswer(other.frontLidClosed(), False)

  def test_set_back_lid_closed(self) -> None:
    """What 'setBackLidClosed' answers."""
    one, other = self.one, self.other
    #  void QLidReading::setBackLidClosed(bool closed)
    one.setBackLidClosed(True)
    self.assertAnswer(one.backLidClosed(), True)
    other.setBackLidClosed(False)

  def test_set_front_lid_closed(self) -> None:
    """What 'setFrontLidClosed' answers."""
    one, other = self.one, self.other
    #  void QLidReading::setFrontLidClosed(bool closed)
    one.setFrontLidClosed(True)
    self.assertAnswer(one.frontLidClosed(), True)
    other.setFrontLidClosed(False)

  def test_made(self) -> None:
    """What a new QLidReading answers."""
    #  QLidReading::QLidReading(QObject *parent)
    parent = QObject()
    made = QLidReading(parent)
    parent2 = QObject()
    made = QLidReading(parent2)
    made = QLidReading()

  def test_back_lid_changed(self) -> None:
    """What 'backLidChanged' answers."""
    one, other = self.one, self.other
    #  void QLidReading::backLidChanged(bool closed)
    self.assertEmits(one.backLidChanged, (True,), (True,))
    self.assertEmits(other.backLidChanged, (False,), (False,))

  def test_front_lid_changed(self) -> None:
    """What 'frontLidChanged' answers."""
    one, other = self.one, self.other
    #  void QLidReading::frontLidChanged(bool closed)
    self.assertEmits(one.frontLidChanged, (True,), (True,))
    self.assertEmits(other.frontLidChanged, (False,), (False,))

class TestQLidReadingOfQt(TestQLidReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
