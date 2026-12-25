"""
TestQGradient asks each function of QGradient what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QColor, QGradient, QGuiApplication

from tests.charon_test import CharonTest


class TestQGradient(CharonTest):
  """The functions of QGradient."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGradient()
    self.other = QGradient()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QGradient::type() const
    self.assertAnswer(one.type(), QGradient.Type.NoGradient)
    self.assertAnswer(other.type(), QGradient.Type.NoGradient)

  def test_spread(self) -> None:
    """What 'spread' answers."""
    one, other = self.one, self.other
    #  Spread QGradient::spread() const
    self.assertAnswer(one.spread(), QGradient.Spread.PadSpread)
    self.assertAnswer(other.spread(), QGradient.Spread.PadSpread)

  def test_coordinate_mode(self) -> None:
    """What 'coordinateMode' answers."""
    one, other = self.one, self.other
    #  CoordinateMode QGradient::coordinateMode() const
    self.assertAnswer(
        one.coordinateMode(), QGradient.CoordinateMode.LogicalMode)
    self.assertAnswer(
        other.coordinateMode(), QGradient.CoordinateMode.LogicalMode)

  def test_interpolation_mode(self) -> None:
    """What 'interpolationMode' answers."""
    one, other = self.one, self.other
    #  InterpolationMode QGradient::interpolationMode() const
    self.assertAnswer(
        one.interpolationMode(),
        QGradient.InterpolationMode.ColorInterpolation)
    self.assertAnswer(
        other.interpolationMode(),
        QGradient.InterpolationMode.ColorInterpolation)

  def test_set_spread(self) -> None:
    """What 'setSpread' answers."""
    one, other = self.one, self.other
    #  void QGradient::setSpread(Spread spread)
    one.setSpread(QGradient.Spread.ReflectSpread)
    self.assertAnswer(one.spread(), QGradient.Spread.ReflectSpread)
    other.setSpread(QGradient.Spread.RepeatSpread)
    self.assertAnswer(other.spread(), QGradient.Spread.RepeatSpread)

  def test_set_color_at(self) -> None:
    """What 'setColorAt' answers."""
    one, other = self.one, self.other
    #  void QGradient::setColorAt(qreal pos, const QColor &color)
    one.setColorAt(1.5, QColor(12, 34, 56))
    other.setColorAt(0.25, QColor(200, 100, 50, 128))

  def test_set_coordinate_mode(self) -> None:
    """What 'setCoordinateMode' answers."""
    one, other = self.one, self.other
    #  void QGradient::setCoordinateMode(CoordinateMode mode)
    one.setCoordinateMode(QGradient.CoordinateMode.StretchToDeviceMode)
    self.assertAnswer(
        one.coordinateMode(), QGradient.CoordinateMode.StretchToDeviceMode)
    other.setCoordinateMode(QGradient.CoordinateMode.ObjectMode)
    self.assertAnswer(
        other.coordinateMode(), QGradient.CoordinateMode.ObjectMode)

  def test_set_interpolation_mode(self) -> None:
    """What 'setInterpolationMode' answers."""
    one, other = self.one, self.other
    #  void QGradient::setInterpolationMode(InterpolationMode mode)
    one.setInterpolationMode(
        QGradient.InterpolationMode.ComponentInterpolation)
    self.assertAnswer(
        one.interpolationMode(),
        QGradient.InterpolationMode.ComponentInterpolation)
    other.setInterpolationMode(
        QGradient.InterpolationMode.ComponentInterpolation)
    self.assertAnswer(
        other.interpolationMode(),
        QGradient.InterpolationMode.ComponentInterpolation)

  def test_made(self) -> None:
    """What a new QGradient answers."""
    one, other = self.one, self.other
    #  QGradient::QGradient()
    made = QGradient()
    #  QGradient::QGradient(Preset a0)
    made = QGradient(QGradient.Preset.WarmFlame)
    self.assertAnswer(made.type(), QGradient.Type.LinearGradient)
    self.assertAnswer(
        made.coordinateMode(), QGradient.CoordinateMode.ObjectMode)
    made = QGradient(QGradient.Preset.PerfectBlue)
    self.assertAnswer(made.type(), QGradient.Type.LinearGradient)
    self.assertAnswer(
        made.coordinateMode(), QGradient.CoordinateMode.ObjectMode)
    #  QGradient::QGradient(const QGradient &other)
    made = QGradient(other)
    made = QGradient(one)
