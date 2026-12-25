"""
TestQKeyFrame asks each function of QKeyFrame what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QKeyFrame
from cutienator.QtGui import QGuiApplication, QVector2D

from tests.charon_test import CharonTest


class TestQKeyFrame(CharonTest):
  """The functions of QKeyFrame."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QKeyFrame(
        QVector2D(1.5, -2.0), QVector2D(0.25, 3.0), QVector2D(4.0, 0.5))
    self.other = QKeyFrame()

  def test_coordinates(self) -> None:
    """What 'coordinates' answers."""
    one, other = self.one, self.other
    #  QVector2D Qt3DAnimation::QKeyFrame::coordinates() const
    self.assertAnswer(one.coordinates(), QVector2D(1.5, -2.0))
    self.assertAnswer(other.coordinates(), QVector2D(0.0, 0.0))

  def test_left_control_point(self) -> None:
    """What 'leftControlPoint' answers."""
    one, other = self.one, self.other
    #  QVector2D Qt3DAnimation::QKeyFrame::leftControlPoint() const
    self.assertAnswer(one.leftControlPoint(), QVector2D(0.25, 3.0))
    self.assertAnswer(other.leftControlPoint(), QVector2D(0.0, 0.0))

  def test_right_control_point(self) -> None:
    """What 'rightControlPoint' answers."""
    one, other = self.one, self.other
    #  QVector2D Qt3DAnimation::QKeyFrame::rightControlPoint() const
    self.assertAnswer(one.rightControlPoint(), QVector2D(4.0, 0.5))
    self.assertAnswer(other.rightControlPoint(), QVector2D(0.0, 0.0))

  def test_interpolation_type(self) -> None:
    """What 'interpolationType' answers."""
    one, other = self.one, self.other
    #  InterpolationType Qt3DAnimation::QKeyFrame::interpolationType() const
    self.assertAnswer(
        one.interpolationType(),
        QKeyFrame.InterpolationType.BezierInterpolation)
    self.assertAnswer(
        other.interpolationType(),
        QKeyFrame.InterpolationType.BezierInterpolation)

  def test_set_coordinates(self) -> None:
    """What 'setCoordinates' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QKeyFrame::setCoordinates(QVector2D coords)
    one.setCoordinates(QVector2D(1.5, -2.0))
    other.setCoordinates(QVector2D(0.25, 3.0))
    self.assertAnswer(other.coordinates(), QVector2D(0.25, 3.0))

  def test_set_left_control_point(self) -> None:
    """What 'setLeftControlPoint' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QKeyFrame::setLeftControlPoint(QVector2D lh)
    one.setLeftControlPoint(QVector2D(1.5, -2.0))
    self.assertAnswer(one.leftControlPoint(), QVector2D(1.5, -2.0))
    other.setLeftControlPoint(QVector2D(0.25, 3.0))
    self.assertAnswer(other.leftControlPoint(), QVector2D(0.25, 3.0))

  def test_set_right_control_point(self) -> None:
    """What 'setRightControlPoint' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QKeyFrame::setRightControlPoint(QVector2D rh)
    one.setRightControlPoint(QVector2D(1.5, -2.0))
    self.assertAnswer(one.rightControlPoint(), QVector2D(1.5, -2.0))
    other.setRightControlPoint(QVector2D(0.25, 3.0))
    self.assertAnswer(other.rightControlPoint(), QVector2D(0.25, 3.0))

  def test_set_interpolation_type(self) -> None:
    """What 'setInterpolationType' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QKeyFrame::setInterpolationType(InterpolationType
    #      interp)
    one.setInterpolationType(QKeyFrame.InterpolationType.LinearInterpolation)
    self.assertAnswer(
        one.interpolationType(),
        QKeyFrame.InterpolationType.LinearInterpolation)
    other.setInterpolationType(
        QKeyFrame.InterpolationType.BezierInterpolation)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QKeyFrame &a0, const QKeyFrame &a1)
    self.assertAnswer(
        one == QKeyFrame(
            QVector2D(1.5, -2.0), QVector2D(0.25, 3.0), QVector2D(4.0, 0.5)),
        True)
    self.assertAnswer(other == QKeyFrame(), True)
    self.assertAnswer(
        one == QKeyFrame(
            QVector2D(1.5, -2.0), QVector2D(0.25, 3.0), QVector2D(4.0, 0.5)),
        True)
    self.assertAnswer(other == QKeyFrame(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QKeyFrame &a0, const QKeyFrame &a1)
    self.assertAnswer(
        one != QKeyFrame(
            QVector2D(1.5, -2.0), QVector2D(0.25, 3.0), QVector2D(4.0, 0.5)),
        False)
    self.assertAnswer(other != QKeyFrame(), False)
    self.assertAnswer(
        one != QKeyFrame(
            QVector2D(1.5, -2.0), QVector2D(0.25, 3.0), QVector2D(4.0, 0.5)),
        False)
    self.assertAnswer(other != QKeyFrame(), False)

  def test_made(self) -> None:
    """What a new QKeyFrame answers."""
    one, other = self.one, self.other
    #  Qt3DAnimation::QKeyFrame::QKeyFrame()
    made = QKeyFrame()
    self.assertAnswer(made.coordinates(), QVector2D(0.0, 0.0))
    self.assertAnswer(made.leftControlPoint(), QVector2D(0.0, 0.0))
    self.assertAnswer(made.rightControlPoint(), QVector2D(0.0, 0.0))
    #  Qt3DAnimation::QKeyFrame::QKeyFrame(QVector2D coords)
    made = QKeyFrame(QVector2D(1.5, -2.0))
    self.assertAnswer(made.leftControlPoint(), QVector2D(0.0, 0.0))
    self.assertAnswer(made.rightControlPoint(), QVector2D(0.0, 0.0))
    self.assertAnswer(
        made.interpolationType(),
        QKeyFrame.InterpolationType.LinearInterpolation)
    made = QKeyFrame(QVector2D(0.25, 3.0))
    self.assertAnswer(made.coordinates(), QVector2D(0.25, 3.0))
    self.assertAnswer(made.leftControlPoint(), QVector2D(0.0, 0.0))
    self.assertAnswer(made.rightControlPoint(), QVector2D(0.0, 0.0))
    self.assertAnswer(
        made.interpolationType(),
        QKeyFrame.InterpolationType.LinearInterpolation)
    #  Qt3DAnimation::QKeyFrame::QKeyFrame(QVector2D coords, QVector2D lh,
    #      QVector2D rh)
    made = QKeyFrame(
        QVector2D(1.5, -2.0), QVector2D(0.25, 3.0), QVector2D(4.0, 0.5))
    made = QKeyFrame(
        QVector2D(0.25, 3.0), QVector2D(4.0, 0.5), QVector2D(1.5, -2.0))
    self.assertAnswer(made.coordinates(), QVector2D(0.25, 3.0))
    self.assertAnswer(made.leftControlPoint(), QVector2D(4.0, 0.5))
    self.assertAnswer(made.rightControlPoint(), QVector2D(1.5, -2.0))
    #  Qt3DAnimation::QKeyFrame::QKeyFrame(const Qt3DAnimation::QKeyFrame
    #      &other)
    made = QKeyFrame(other)
    self.assertAnswer(made.coordinates(), QVector2D(0.0, 0.0))
    self.assertAnswer(made.leftControlPoint(), QVector2D(0.0, 0.0))
    self.assertAnswer(made.rightControlPoint(), QVector2D(0.0, 0.0))
    made = QKeyFrame(one)
