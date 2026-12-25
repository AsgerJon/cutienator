"""
TestQRasterMode asks each function of QRasterMode what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QRasterMode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQRasterMode(CharonTest):
  """The functions of QRasterMode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRasterMode()
    self.other = QRasterMode()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QRasterMode::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QRasterMode.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QRasterMode.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRasterMode.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRasterMode.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QRasterMode::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_raster_mode(self) -> None:
    """What 'rasterMode' answers."""
    one, other = self.one, self.other
    #  RasterMode Qt3DRender::QRasterMode::rasterMode() const
    self.assertAnswer(one.rasterMode(), QRasterMode.RasterMode.Fill)
    self.assertAnswer(other.rasterMode(), QRasterMode.RasterMode.Fill)

  def test_face_mode(self) -> None:
    """What 'faceMode' answers."""
    one, other = self.one, self.other
    #  FaceMode Qt3DRender::QRasterMode::faceMode() const
    self.assertAnswer(one.faceMode(), QRasterMode.FaceMode.FrontAndBack)
    self.assertAnswer(other.faceMode(), QRasterMode.FaceMode.FrontAndBack)

  def test_set_raster_mode(self) -> None:
    """What 'setRasterMode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRasterMode::setRasterMode(RasterMode rasterMode)
    one.setRasterMode(QRasterMode.RasterMode.Points)
    self.assertAnswer(one.rasterMode(), QRasterMode.RasterMode.Points)
    other.setRasterMode(QRasterMode.RasterMode.Fill)

  def test_set_face_mode(self) -> None:
    """What 'setFaceMode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRasterMode::setFaceMode(FaceMode faceMode)
    one.setFaceMode(QRasterMode.FaceMode.Front)
    self.assertAnswer(one.faceMode(), QRasterMode.FaceMode.Front)
    other.setFaceMode(QRasterMode.FaceMode.FrontAndBack)

  def test_made(self) -> None:
    """What a new QRasterMode answers."""
    #  Qt3DRender::QRasterMode::QRasterMode(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QRasterMode(parent)
    parent2 = QNode()
    made = QRasterMode(parent2)
    made = QRasterMode()

  def test_raster_mode_changed(self) -> None:
    """What 'rasterModeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRasterMode::rasterModeChanged(RasterMode rasterMode)
    self.assertEmits(
        one.rasterModeChanged,
        (QRasterMode.RasterMode.Points,),
        (QRasterMode.RasterMode.Points,))
    self.assertEmits(
        other.rasterModeChanged,
        (QRasterMode.RasterMode.Fill,),
        (QRasterMode.RasterMode.Fill,))

  def test_face_mode_changed(self) -> None:
    """What 'faceModeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRasterMode::faceModeChanged(FaceMode faceMode)
    self.assertEmits(
        one.faceModeChanged,
        (QRasterMode.FaceMode.Front,),
        (QRasterMode.FaceMode.Front,))
    self.assertEmits(
        other.faceModeChanged,
        (QRasterMode.FaceMode.FrontAndBack,),
        (QRasterMode.FaceMode.FrontAndBack,))
