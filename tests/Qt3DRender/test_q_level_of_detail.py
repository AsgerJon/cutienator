"""
TestQLevelOfDetail asks each function of QLevelOfDetail what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QCamera, QLevelOfDetail
from cutienator.Qt3DRender import QLevelOfDetailBoundingSphere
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

  def test_volume_override(self) -> None:
    """What 'volumeOverride' answers."""
    one, other = self.one, self.other
    #  QLevelOfDetailBoundingSphere
    #      Qt3DRender::QLevelOfDetail::volumeOverride() const
    given = one.volumeOverride()
    self.assertIs(type(given), QLevelOfDetailBoundingSphere)
    given = other.volumeOverride()
    self.assertIs(type(given), QLevelOfDetailBoundingSphere)

  def test_set_camera(self) -> None:
    """What 'setCamera' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLevelOfDetail::setCamera(QCamera *camera)
    camera = QCamera()
    one.setCamera(camera)
    camera2 = QCamera()
    other.setCamera(camera2)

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

  def test_set_thresholds(self) -> None:
    """What 'setThresholds' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLevelOfDetail::setThresholds(const QList<qreal>
    #      &thresholds)
    one.setThresholds(
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(
        one.thresholds(),
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    other.setThresholds(
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(
        other.thresholds(),
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))

  def test_set_volume_override(self) -> None:
    """What 'setVolumeOverride' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLevelOfDetail::setVolumeOverride(const
    #      QLevelOfDetailBoundingSphere &volumeOverride)
    one.setVolumeOverride(
        QLevelOfDetailBoundingSphere(QVector3D(1.5, -2.0, 0.5), 1.5))
    other.setVolumeOverride(QLevelOfDetailBoundingSphere())

  def test_made(self) -> None:
    """What a new QLevelOfDetail answers."""
    #  Qt3DRender::QLevelOfDetail::QLevelOfDetail(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QLevelOfDetail(parent)
    parent2 = QNode()
    made = QLevelOfDetail(parent2)
    made = QLevelOfDetail()

  def test_create_bounding_sphere(self) -> None:
    """What 'createBoundingSphere' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QLevelOfDetailBoundingSphere
    #      Qt3DRender::QLevelOfDetail::createBoundingSphere(const QVector3D
    #      &center, float radius)
    given = one.createBoundingSphere(QVector3D(1.5, -2.0, 0.5), 1.5)
    self.assertIs(type(given), QLevelOfDetailBoundingSphere)
    self.assertAnswer(given.center(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(given.radius(), 1.5)
    given = other.createBoundingSphere(QVector3D(0.25, 3.0, 1.0), 0.25)
    self.assertIs(type(given), QLevelOfDetailBoundingSphere)
    self.assertAnswer(given.center(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(given.radius(), 0.25)

  def test_camera_changed(self) -> None:
    """What 'cameraChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLevelOfDetail::cameraChanged(QCamera *camera)
    camera = QCamera()
    self.assertEmits(one.cameraChanged, (camera,), (camera,))
    camera2 = QCamera()
    self.assertEmits(other.cameraChanged, (camera2,), (camera2,))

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

  def test_thresholds_changed(self) -> None:
    """What 'thresholdsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLevelOfDetail::thresholdsChanged(const QList<qreal>
    #      &thresholds)
    self.assertEmits(
        one.thresholdsChanged,
        (QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]),),
        (QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]),))
    self.assertEmits(
        other.thresholdsChanged,
        (QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]),),
        (QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]),))
