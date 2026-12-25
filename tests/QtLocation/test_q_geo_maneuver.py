"""
TestQGeoManeuver asks each function of QGeoManeuver what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QGeoManeuver

from tests.charon_test import CharonTest


class TestQGeoManeuver(CharonTest):
  """The functions of QGeoManeuver."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoManeuver()
    self.other = QGeoManeuver()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QGeoManeuver::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_instruction_text(self) -> None:
    """What 'instructionText' answers."""
    one, other = self.one, self.other
    #  QString QGeoManeuver::instructionText() const
    self.assertAnswer(one.instructionText(), '')
    self.assertAnswer(other.instructionText(), '')

  def test_direction(self) -> None:
    """What 'direction' answers."""
    one, other = self.one, self.other
    #  InstructionDirection QGeoManeuver::direction() const
    self.assertAnswer(
        one.direction(), QGeoManeuver.InstructionDirection.NoDirection)
    self.assertAnswer(
        other.direction(), QGeoManeuver.InstructionDirection.NoDirection)

  def test_time_to_next_instruction(self) -> None:
    """What 'timeToNextInstruction' answers."""
    one, other = self.one, self.other
    #  int QGeoManeuver::timeToNextInstruction() const
    self.assertAnswer(one.timeToNextInstruction(), 0)
    self.assertAnswer(other.timeToNextInstruction(), 0)

  def test_distance_to_next_instruction(self) -> None:
    """What 'distanceToNextInstruction' answers."""
    one, other = self.one, self.other
    #  qreal QGeoManeuver::distanceToNextInstruction() const
    self.assertAnswer(one.distanceToNextInstruction(), 0.0)
    self.assertAnswer(other.distanceToNextInstruction(), 0.0)

  def test_extended_attributes(self) -> None:
    """What 'extendedAttributes' answers."""
    one, other = self.one, self.other
    #  QVariantMap QGeoManeuver::extendedAttributes() const
    self.assertAnswer(one.extendedAttributes(), QMap[str, QVariant]({}))
    self.assertAnswer(other.extendedAttributes(), QMap[str, QVariant]({}))

  def test_set_instruction_text(self) -> None:
    """What 'setInstructionText' answers."""
    one, other = self.one, self.other
    #  void QGeoManeuver::setInstructionText(const QString &instructionText)
    one.setInstructionText('Hello World')
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.instructionText(), 'Hello World')
    other.setInstructionText('abcdefgh')
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.instructionText(), 'abcdefgh')

  def test_set_direction(self) -> None:
    """What 'setDirection' answers."""
    one, other = self.one, self.other
    #  void QGeoManeuver::setDirection(InstructionDirection direction)
    one.setDirection(QGeoManeuver.InstructionDirection.DirectionForward)
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(
        one.direction(), QGeoManeuver.InstructionDirection.DirectionForward)
    other.setDirection(QGeoManeuver.InstructionDirection.DirectionBearLeft)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(
        other.direction(),
        QGeoManeuver.InstructionDirection.DirectionBearLeft)

  def test_set_time_to_next_instruction(self) -> None:
    """What 'setTimeToNextInstruction' answers."""
    one, other = self.one, self.other
    #  void QGeoManeuver::setTimeToNextInstruction(int secs)
    one.setTimeToNextInstruction(2)
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.timeToNextInstruction(), 2)
    other.setTimeToNextInstruction(3)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.timeToNextInstruction(), 3)

  def test_set_distance_to_next_instruction(self) -> None:
    """What 'setDistanceToNextInstruction' answers."""
    one, other = self.one, self.other
    #  void QGeoManeuver::setDistanceToNextInstruction(qreal distance)
    one.setDistanceToNextInstruction(1.5)
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.distanceToNextInstruction(), 1.5)
    other.setDistanceToNextInstruction(0.25)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.distanceToNextInstruction(), 0.25)

  def test_made(self) -> None:
    """What a new QGeoManeuver answers."""
    one, other = self.one, self.other
    #  QGeoManeuver::QGeoManeuver()
    made = QGeoManeuver()
    #  QGeoManeuver::QGeoManeuver(const QGeoManeuver &other)
    made = QGeoManeuver(other)
    made = QGeoManeuver(one)
