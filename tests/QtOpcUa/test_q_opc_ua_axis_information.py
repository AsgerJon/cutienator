"""
TestQOpcUaAxisInformation asks each function of QOpcUaAxisInformation what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtOpcUa import QOpcUa, QOpcUaAxisInformation
from cutienator.QtOpcUa import QOpcUaEUInformation, QOpcUaLocalizedText
from cutienator.QtOpcUa import QOpcUaRange

from tests.charon_test import CharonTest


class TestQOpcUaAxisInformation(CharonTest):
  """The functions of QOpcUaAxisInformation."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaAxisInformation()
    self.other = QOpcUaAxisInformation()

  def test_engineering_units(self) -> None:
    """What 'engineeringUnits' answers."""
    one, other = self.one, self.other
    #  QOpcUaEUInformation QOpcUaAxisInformation::engineeringUnits() const
    given = one.engineeringUnits()
    self.assertIs(type(given), QOpcUaEUInformation)
    given = other.engineeringUnits()
    self.assertIs(type(given), QOpcUaEUInformation)

  def test_e_urange(self) -> None:
    """What 'eURange' answers."""
    one, other = self.one, self.other
    #  QOpcUaRange QOpcUaAxisInformation::eURange() const
    given = one.eURange()
    self.assertIs(type(given), QOpcUaRange)
    given = other.eURange()
    self.assertIs(type(given), QOpcUaRange)

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QOpcUaLocalizedText QOpcUaAxisInformation::title() const
    given = one.title()
    self.assertIs(type(given), QOpcUaLocalizedText)
    given = other.title()
    self.assertIs(type(given), QOpcUaLocalizedText)

  def test_axis_scale_type(self) -> None:
    """What 'axisScaleType' answers."""
    one, other = self.one, self.other
    #  QOpcUa::AxisScale QOpcUaAxisInformation::axisScaleType() const
    self.assertAnswer(one.axisScaleType(), QOpcUa.AxisScale.Linear)
    self.assertAnswer(other.axisScaleType(), QOpcUa.AxisScale.Linear)

  def test_axis_steps(self) -> None:
    """What 'axisSteps' answers."""
    one, other = self.one, self.other
    #  QList<double> QOpcUaAxisInformation::axisSteps() const
    self.assertAnswer(one.axisSteps(), QList[float]([]))
    self.assertAnswer(other.axisSteps(), QList[float]([]))

  def test_set_engineering_units(self) -> None:
    """What 'setEngineeringUnits' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAxisInformation::setEngineeringUnits(const
    #      QOpcUaEUInformation &engineeringUnits)
    one.setEngineeringUnits(QOpcUaEUInformation())
    other.setEngineeringUnits(QOpcUaEUInformation())

  def test_set_eurange(self) -> None:
    """What 'setEURange' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAxisInformation::setEURange(const QOpcUaRange &eURange)
    one.setEURange(QOpcUaRange(1.5, 0.25))
    other.setEURange(QOpcUaRange())

  def test_set_title(self) -> None:
    """What 'setTitle' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAxisInformation::setTitle(const QOpcUaLocalizedText &title)
    one.setTitle(QOpcUaLocalizedText('Hello World', 'abcdefgh'))
    other.setTitle(QOpcUaLocalizedText())

  def test_set_axis_scale_type(self) -> None:
    """What 'setAxisScaleType' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAxisInformation::setAxisScaleType(QOpcUa::AxisScale
    #      axisScaleType)
    one.setAxisScaleType(QOpcUa.AxisScale.Log)
    self.assertAnswer(one.axisScaleType(), QOpcUa.AxisScale.Log)
    other.setAxisScaleType(QOpcUa.AxisScale.Ln)
    self.assertAnswer(other.axisScaleType(), QOpcUa.AxisScale.Ln)

  def test_set_axis_steps(self) -> None:
    """What 'setAxisSteps' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAxisInformation::setAxisSteps(const QList<double>
    #      &axisSteps)
    one.setAxisSteps(
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(
        one.axisSteps(),
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    other.setAxisSteps(
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(
        other.axisSteps(),
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaAxisInformation::operator==(const QOpcUaAxisInformation
    #      &rhs) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaAxisInformation(), True)

  def test_made(self) -> None:
    """What a new QOpcUaAxisInformation answers."""
    one, other = self.one, self.other
    #  QOpcUaAxisInformation::QOpcUaAxisInformation()
    made = QOpcUaAxisInformation()
    #  QOpcUaAxisInformation::QOpcUaAxisInformation(const QOpcUaEUInformation
    #      &engineeringUnits, const QOpcUaRange &eURange, const
    #      QOpcUaLocalizedText &title, const QOpcUa::AxisScale
    #      &axisScaleType, const QList<double> &axisSteps)
    made = QOpcUaAxisInformation(
        QOpcUaEUInformation(),
        QOpcUaRange(1.5, 0.25),
        QOpcUaLocalizedText('Hello World', 'abcdefgh'),
        QOpcUa.AxisScale.Log,
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(made.axisScaleType(), QOpcUa.AxisScale.Log)
    self.assertAnswer(
        made.axisSteps(),
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    made = QOpcUaAxisInformation(
        QOpcUaEUInformation(),
        QOpcUaRange(),
        QOpcUaLocalizedText(),
        QOpcUa.AxisScale.Ln,
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(made.axisScaleType(), QOpcUa.AxisScale.Ln)
    self.assertAnswer(
        made.axisSteps(),
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    #  QOpcUaAxisInformation::QOpcUaAxisInformation(const
    #      QOpcUaAxisInformation &a0)
    made = QOpcUaAxisInformation(other)
    made = QOpcUaAxisInformation(one)

  def test_axis_steps_ref(self) -> None:
    """What 'axisStepsRef' answers."""
    one, other = self.one, self.other
    #  QList<double> &QOpcUaAxisInformation::axisStepsRef()
    self.assertAnswer(one.axisStepsRef(), QList[float]([]))
    self.assertAnswer(other.axisStepsRef(), QList[float]([]))
