"""
TestQLevelOfDetail asks each function of QLevelOfDetail what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QLevelOfDetail
from cutienator.QtCore import QList
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQLevelOfDetail(CharonTest):
  """The functions of QLevelOfDetail."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLevelOfDetail()
    self.other = QLevelOfDetail()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QLevelOfDetail::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QLevelOfDetail.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QLevelOfDetail.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLevelOfDetail.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QLevelOfDetail.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QLevelOfDetail::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_camera(self) -> None:
    """What 'camera' answers."""
    one, other = self.one, self.other
    #  QCamera *Qt3DRender::QLevelOfDetail::camera() const
    self.assertIsNone(one.camera())
    self.assertIsNone(other.camera())

  def test_current_index(self) -> None:
    """What 'currentIndex' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QLevelOfDetail::currentIndex() const
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(other.currentIndex(), 0)

  def test_threshold_type(self) -> None:
    """What 'thresholdType' answers."""
    one, other = self.one, self.other
    #  ThresholdType Qt3DRender::QLevelOfDetail::thresholdType() const
    self.assertAnswer(
        one.thresholdType(),
        QLevelOfDetail.ThresholdType.DistanceToCameraThreshold)
    self.assertAnswer(
        other.thresholdType(),
        QLevelOfDetail.ThresholdType.DistanceToCameraThreshold)

  def test_thresholds(self) -> None:
    """What 'thresholds' answers."""
    one, other = self.one, self.other
    #  QList<qreal> Qt3DRender::QLevelOfDetail::thresholds() const
    self.assertAnswer(one.thresholds(), QList[float]([]))
    self.assertAnswer(other.thresholds(), QList[float]([]))

  def test_set_current_index(self) -> None:
    """What 'setCurrentIndex' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLevelOfDetail::setCurrentIndex(int currentIndex)
    one.setCurrentIndex(2)
    self.assertAnswer(one.currentIndex(), 2)
    other.setCurrentIndex(3)
    self.assertAnswer(other.currentIndex(), 3)

  def test_set_threshold_type(self) -> None:
    """What 'setThresholdType' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLevelOfDetail::setThresholdType(ThresholdType
    #      thresholdType)
    one.setThresholdType(
        QLevelOfDetail.ThresholdType.ProjectedScreenPixelSizeThreshold)
    self.assertAnswer(
        one.thresholdType(),
        QLevelOfDetail.ThresholdType.ProjectedScreenPixelSizeThreshold)
    other.setThresholdType(
        QLevelOfDetail.ThresholdType.ProjectedScreenPixelSizeThreshold)
    self.assertAnswer(
        other.thresholdType(),
        QLevelOfDetail.ThresholdType.ProjectedScreenPixelSizeThreshold)

  def test_create_bounding_sphere(self) -> None:
    """What 'createBoundingSphere' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QLevelOfDetailBoundingSphere
    #      Qt3DRender::QLevelOfDetail::createBoundingSphere(const QVector3D
    #      &center, float radius)
    one.createBoundingSphere(QVector3D(1.5, -2.0, 0.5), 1.5)
    other.createBoundingSphere(QVector3D(0.25, 3.0, 1.0), 0.25)

  def test_current_index_changed(self) -> None:
    """What 'currentIndexChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLevelOfDetail::currentIndexChanged(int currentIndex)
    self.assertEmits(one.currentIndexChanged, (2,), (2,))
    self.assertEmits(other.currentIndexChanged, (3,), (3,))

  def test_threshold_type_changed(self) -> None:
    """What 'thresholdTypeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLevelOfDetail::thresholdTypeChanged(ThresholdType
    #      thresholdType)
    self.assertEmits(
        one.thresholdTypeChanged,
        (QLevelOfDetail.ThresholdType.ProjectedScreenPixelSizeThreshold,),
        (QLevelOfDetail.ThresholdType.ProjectedScreenPixelSizeThreshold,))
    self.assertEmits(
        other.thresholdTypeChanged,
        (QLevelOfDetail.ThresholdType.ProjectedScreenPixelSizeThreshold,),
        (QLevelOfDetail.ThresholdType.ProjectedScreenPixelSizeThreshold,))
