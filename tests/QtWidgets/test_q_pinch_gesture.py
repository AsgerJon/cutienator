"""
TestQPinchGesture asks each function of QPinchGesture what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPointF
from cutienator.QtWidgets import QApplication, QPinchGesture

from tests.charon_test import CharonTest


class TestQPinchGesture(CharonTest):
  """The functions of QPinchGesture."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPinchGesture()
    self.other = QPinchGesture()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPinchGesture::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPinchGesture.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPinchGesture.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPinchGesture.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPinchGesture.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPinchGesture::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_total_change_flags(self) -> None:
    """What 'totalChangeFlags' answers."""
    one, other = self.one, self.other
    #  ChangeFlags QPinchGesture::totalChangeFlags() const
    self.assertAnswer(one.totalChangeFlags(), QPinchGesture.ChangeFlags(0))
    self.assertAnswer(other.totalChangeFlags(), QPinchGesture.ChangeFlags(0))

  def test_change_flags(self) -> None:
    """What 'changeFlags' answers."""
    one, other = self.one, self.other
    #  ChangeFlags QPinchGesture::changeFlags() const
    self.assertAnswer(one.changeFlags(), QPinchGesture.ChangeFlags(0))
    self.assertAnswer(other.changeFlags(), QPinchGesture.ChangeFlags(0))

  def test_start_center_point(self) -> None:
    """What 'startCenterPoint' answers."""
    one, other = self.one, self.other
    #  QPointF QPinchGesture::startCenterPoint() const
    self.assertAnswer(one.startCenterPoint(), QPointF(0.0, 0.0))
    self.assertAnswer(other.startCenterPoint(), QPointF(0.0, 0.0))

  def test_last_center_point(self) -> None:
    """What 'lastCenterPoint' answers."""
    one, other = self.one, self.other
    #  QPointF QPinchGesture::lastCenterPoint() const
    self.assertAnswer(one.lastCenterPoint(), QPointF(0.0, 0.0))
    self.assertAnswer(other.lastCenterPoint(), QPointF(0.0, 0.0))

  def test_center_point(self) -> None:
    """What 'centerPoint' answers."""
    one, other = self.one, self.other
    #  QPointF QPinchGesture::centerPoint() const
    self.assertAnswer(one.centerPoint(), QPointF(0.0, 0.0))
    self.assertAnswer(other.centerPoint(), QPointF(0.0, 0.0))

  def test_total_scale_factor(self) -> None:
    """What 'totalScaleFactor' answers."""
    one, other = self.one, self.other
    #  qreal QPinchGesture::totalScaleFactor() const
    self.assertAnswer(one.totalScaleFactor(), 1.0)
    self.assertAnswer(other.totalScaleFactor(), 1.0)

  def test_last_scale_factor(self) -> None:
    """What 'lastScaleFactor' answers."""
    one, other = self.one, self.other
    #  qreal QPinchGesture::lastScaleFactor() const
    self.assertAnswer(one.lastScaleFactor(), 1.0)
    self.assertAnswer(other.lastScaleFactor(), 1.0)

  def test_scale_factor(self) -> None:
    """What 'scaleFactor' answers."""
    one, other = self.one, self.other
    #  qreal QPinchGesture::scaleFactor() const
    self.assertAnswer(one.scaleFactor(), 1.0)
    self.assertAnswer(other.scaleFactor(), 1.0)

  def test_total_rotation_angle(self) -> None:
    """What 'totalRotationAngle' answers."""
    one, other = self.one, self.other
    #  qreal QPinchGesture::totalRotationAngle() const
    self.assertAnswer(one.totalRotationAngle(), 0.0)
    self.assertAnswer(other.totalRotationAngle(), 0.0)

  def test_last_rotation_angle(self) -> None:
    """What 'lastRotationAngle' answers."""
    one, other = self.one, self.other
    #  qreal QPinchGesture::lastRotationAngle() const
    self.assertAnswer(one.lastRotationAngle(), 0.0)
    self.assertAnswer(other.lastRotationAngle(), 0.0)

  def test_rotation_angle(self) -> None:
    """What 'rotationAngle' answers."""
    one, other = self.one, self.other
    #  qreal QPinchGesture::rotationAngle() const
    self.assertAnswer(one.rotationAngle(), 0.0)
    self.assertAnswer(other.rotationAngle(), 0.0)

  def test_set_total_change_flags(self) -> None:
    """What 'setTotalChangeFlags' answers."""
    one, other = self.one, self.other
    #  void QPinchGesture::setTotalChangeFlags(ChangeFlags value)
    one.setTotalChangeFlags(QPinchGesture.ChangeFlags.ScaleFactorChanged)
    self.assertAnswer(
        one.totalChangeFlags(), QPinchGesture.ChangeFlags.ScaleFactorChanged)
    other.setTotalChangeFlags(QPinchGesture.ChangeFlags.CenterPointChanged)
    self.assertAnswer(
        other.totalChangeFlags(),
        QPinchGesture.ChangeFlags.CenterPointChanged)

  def test_set_change_flags(self) -> None:
    """What 'setChangeFlags' answers."""
    one, other = self.one, self.other
    #  void QPinchGesture::setChangeFlags(ChangeFlags value)
    one.setChangeFlags(QPinchGesture.ChangeFlags.ScaleFactorChanged)
    self.assertAnswer(
        one.changeFlags(), QPinchGesture.ChangeFlags.ScaleFactorChanged)
    other.setChangeFlags(QPinchGesture.ChangeFlags.CenterPointChanged)
    self.assertAnswer(
        other.changeFlags(), QPinchGesture.ChangeFlags.CenterPointChanged)

  def test_set_start_center_point(self) -> None:
    """What 'setStartCenterPoint' answers."""
    one, other = self.one, self.other
    #  void QPinchGesture::setStartCenterPoint(const QPointF &value)
    one.setStartCenterPoint(QPointF(1.5, -2.0))
    self.assertAnswer(one.startCenterPoint(), QPointF(1.5, -2.0))
    other.setStartCenterPoint(QPointF(-0.75, 3.25))
    self.assertAnswer(other.startCenterPoint(), QPointF(-0.75, 3.25))

  def test_set_last_center_point(self) -> None:
    """What 'setLastCenterPoint' answers."""
    one, other = self.one, self.other
    #  void QPinchGesture::setLastCenterPoint(const QPointF &value)
    one.setLastCenterPoint(QPointF(1.5, -2.0))
    self.assertAnswer(one.lastCenterPoint(), QPointF(1.5, -2.0))
    other.setLastCenterPoint(QPointF(-0.75, 3.25))
    self.assertAnswer(other.lastCenterPoint(), QPointF(-0.75, 3.25))

  def test_set_center_point(self) -> None:
    """What 'setCenterPoint' answers."""
    one, other = self.one, self.other
    #  void QPinchGesture::setCenterPoint(const QPointF &value)
    one.setCenterPoint(QPointF(1.5, -2.0))
    self.assertAnswer(one.centerPoint(), QPointF(1.5, -2.0))
    other.setCenterPoint(QPointF(-0.75, 3.25))
    self.assertAnswer(other.centerPoint(), QPointF(-0.75, 3.25))

  def test_set_total_scale_factor(self) -> None:
    """What 'setTotalScaleFactor' answers."""
    one, other = self.one, self.other
    #  void QPinchGesture::setTotalScaleFactor(qreal value)
    one.setTotalScaleFactor(1.5)
    self.assertAnswer(one.totalScaleFactor(), 1.5)
    other.setTotalScaleFactor(0.25)
    self.assertAnswer(other.totalScaleFactor(), 0.25)

  def test_set_last_scale_factor(self) -> None:
    """What 'setLastScaleFactor' answers."""
    one, other = self.one, self.other
    #  void QPinchGesture::setLastScaleFactor(qreal value)
    one.setLastScaleFactor(1.5)
    self.assertAnswer(one.lastScaleFactor(), 1.5)
    other.setLastScaleFactor(0.25)
    self.assertAnswer(other.lastScaleFactor(), 0.25)

  def test_set_scale_factor(self) -> None:
    """What 'setScaleFactor' answers."""
    one, other = self.one, self.other
    #  void QPinchGesture::setScaleFactor(qreal value)
    one.setScaleFactor(1.5)
    self.assertAnswer(one.scaleFactor(), 1.5)
    other.setScaleFactor(0.25)
    self.assertAnswer(other.scaleFactor(), 0.25)

  def test_set_total_rotation_angle(self) -> None:
    """What 'setTotalRotationAngle' answers."""
    one, other = self.one, self.other
    #  void QPinchGesture::setTotalRotationAngle(qreal value)
    one.setTotalRotationAngle(1.5)
    self.assertAnswer(one.totalRotationAngle(), 1.5)
    other.setTotalRotationAngle(0.25)
    self.assertAnswer(other.totalRotationAngle(), 0.25)

  def test_set_last_rotation_angle(self) -> None:
    """What 'setLastRotationAngle' answers."""
    one, other = self.one, self.other
    #  void QPinchGesture::setLastRotationAngle(qreal value)
    one.setLastRotationAngle(1.5)
    self.assertAnswer(one.lastRotationAngle(), 1.5)
    other.setLastRotationAngle(0.25)
    self.assertAnswer(other.lastRotationAngle(), 0.25)

  def test_set_rotation_angle(self) -> None:
    """What 'setRotationAngle' answers."""
    one, other = self.one, self.other
    #  void QPinchGesture::setRotationAngle(qreal value)
    one.setRotationAngle(1.5)
    self.assertAnswer(one.rotationAngle(), 1.5)
    other.setRotationAngle(0.25)
    self.assertAnswer(other.rotationAngle(), 0.25)

  def test_made(self) -> None:
    """What a new QPinchGesture answers."""
    #  QPinchGesture::QPinchGesture(QObject *parent)
    parent = QObject()
    made = QPinchGesture(parent)
    parent2 = QObject()
    made = QPinchGesture(parent2)
    made = QPinchGesture()
