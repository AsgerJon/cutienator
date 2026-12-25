"""
TestQOrbitCameraController asks each function of QOrbitCameraController what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QOrbitCameraController
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQOrbitCameraController(CharonTest):
  """The functions of QOrbitCameraController."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOrbitCameraController()
    self.other = QOrbitCameraController()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QOrbitCameraController::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QOrbitCameraController.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QOrbitCameraController.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QOrbitCameraController.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QOrbitCameraController.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QOrbitCameraController::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_zoom_in_limit(self) -> None:
    """What 'zoomInLimit' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QOrbitCameraController::zoomInLimit() const
    self.assertAnswer(one.zoomInLimit(), 2.0)
    self.assertAnswer(other.zoomInLimit(), 2.0)

  def test_up_vector(self) -> None:
    """What 'upVector' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DExtras::QOrbitCameraController::upVector() const
    self.assertAnswer(one.upVector(), QVector3D(0.0, 1.0, 0.0))
    self.assertAnswer(other.upVector(), QVector3D(0.0, 1.0, 0.0))

  def test_inverse_xtranslate(self) -> None:
    """What 'inverseXTranslate' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QOrbitCameraController::inverseXTranslate() const
    self.assertAnswer(one.inverseXTranslate(), False)
    self.assertAnswer(other.inverseXTranslate(), False)

  def test_inverse_ytranslate(self) -> None:
    """What 'inverseYTranslate' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QOrbitCameraController::inverseYTranslate() const
    self.assertAnswer(one.inverseYTranslate(), False)
    self.assertAnswer(other.inverseYTranslate(), False)

  def test_inverse_pan(self) -> None:
    """What 'inversePan' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QOrbitCameraController::inversePan() const
    self.assertAnswer(one.inversePan(), False)
    self.assertAnswer(other.inversePan(), False)

  def test_inverse_tilt(self) -> None:
    """What 'inverseTilt' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QOrbitCameraController::inverseTilt() const
    self.assertAnswer(one.inverseTilt(), False)
    self.assertAnswer(other.inverseTilt(), False)

  def test_zoom_translate_view_center(self) -> None:
    """What 'zoomTranslateViewCenter' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QOrbitCameraController::zoomTranslateViewCenter()
    #      const
    self.assertAnswer(one.zoomTranslateViewCenter(), True)
    self.assertAnswer(other.zoomTranslateViewCenter(), True)

  def test_set_zoom_in_limit(self) -> None:
    """What 'setZoomInLimit' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QOrbitCameraController::setZoomInLimit(float
    #      zoomInLimit)
    one.setZoomInLimit(1.5)
    self.assertAnswer(one.zoomInLimit(), 1.5)
    other.setZoomInLimit(0.25)
    self.assertAnswer(other.zoomInLimit(), 0.25)

  def test_set_up_vector(self) -> None:
    """What 'setUpVector' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QOrbitCameraController::setUpVector(const QVector3D
    #      &upVector)
    one.setUpVector(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.upVector(), QVector3D(1.5, -2.0, 0.5))
    other.setUpVector(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.upVector(), QVector3D(0.25, 3.0, 1.0))

  def test_set_inverse_xtranslate(self) -> None:
    """What 'setInverseXTranslate' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QOrbitCameraController::setInverseXTranslate(bool
    #      isInverse)
    one.setInverseXTranslate(True)
    self.assertAnswer(one.inverseXTranslate(), True)
    other.setInverseXTranslate(False)

  def test_set_inverse_ytranslate(self) -> None:
    """What 'setInverseYTranslate' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QOrbitCameraController::setInverseYTranslate(bool
    #      isInverse)
    one.setInverseYTranslate(True)
    self.assertAnswer(one.inverseYTranslate(), True)
    other.setInverseYTranslate(False)

  def test_set_inverse_pan(self) -> None:
    """What 'setInversePan' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QOrbitCameraController::setInversePan(bool isInverse)
    one.setInversePan(True)
    self.assertAnswer(one.inversePan(), True)
    other.setInversePan(False)

  def test_set_inverse_tilt(self) -> None:
    """What 'setInverseTilt' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QOrbitCameraController::setInverseTilt(bool
    #      isInverse)
    one.setInverseTilt(True)
    self.assertAnswer(one.inverseTilt(), True)
    other.setInverseTilt(False)

  def test_set_zoom_translate_view_center(self) -> None:
    """What 'setZoomTranslateViewCenter' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QOrbitCameraController::setZoomTranslateViewCenter(
    #      bool isTranslate)
    one.setZoomTranslateViewCenter(True)
    other.setZoomTranslateViewCenter(False)
    self.assertAnswer(other.zoomTranslateViewCenter(), False)

  def test_made(self) -> None:
    """What a new QOrbitCameraController answers."""
    #  Qt3DExtras::QOrbitCameraController::QOrbitCameraController(
    #      Qt3DCore::QNode *parent)
    parent = QNode()
    made = QOrbitCameraController(parent)
    parent2 = QNode()
    made = QOrbitCameraController(parent2)
    made = QOrbitCameraController()

  def test_zoom_in_limit_changed(self) -> None:
    """What 'zoomInLimitChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QOrbitCameraController::zoomInLimitChanged()
    self.assertEmits(one.zoomInLimitChanged, (), ())
    self.assertEmits(other.zoomInLimitChanged, (), ())

  def test_up_vector_changed(self) -> None:
    """What 'upVectorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QOrbitCameraController::upVectorChanged(const
    #      QVector3D &upVector)
    self.assertEmits(
        one.upVectorChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.upVectorChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_inverse_xtranslate_changed(self) -> None:
    """What 'inverseXTranslateChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QOrbitCameraController::inverseXTranslateChanged(bool
    #      isInverse)
    self.assertEmits(one.inverseXTranslateChanged, (True,), (True,))
    self.assertEmits(other.inverseXTranslateChanged, (False,), (False,))

  def test_inverse_ytranslate_changed(self) -> None:
    """What 'inverseYTranslateChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QOrbitCameraController::inverseYTranslateChanged(bool
    #      isInverse)
    self.assertEmits(one.inverseYTranslateChanged, (True,), (True,))
    self.assertEmits(other.inverseYTranslateChanged, (False,), (False,))

  def test_inverse_pan_changed(self) -> None:
    """What 'inversePanChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QOrbitCameraController::inversePanChanged(bool
    #      isInverse)
    self.assertEmits(one.inversePanChanged, (True,), (True,))
    self.assertEmits(other.inversePanChanged, (False,), (False,))

  def test_inverse_tilt_changed(self) -> None:
    """What 'inverseTiltChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QOrbitCameraController::inverseTiltChanged(bool
    #      isInverse)
    self.assertEmits(one.inverseTiltChanged, (True,), (True,))
    self.assertEmits(other.inverseTiltChanged, (False,), (False,))

  def test_zoom_translate_view_center_changed(self) -> None:
    """What 'zoomTranslateViewCenterChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QOrbitCameraController::zoomTranslateViewCenterChange
    #      d(bool isTranslate)
    self.assertEmits(one.zoomTranslateViewCenterChanged, (True,), (True,))
    self.assertEmits(
        other.zoomTranslateViewCenterChanged, (False,), (False,))
