"""
TestQCustom3DItem asks each function of QCustom3DItem what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QObject
from cutienator.QtGraphs import QCustom3DItem
from cutienator.QtGui import QGuiApplication, QImage, QQuaternion, QVector3D

from tests.charon_test import CharonTest


class TestQCustom3DItem(CharonTest):
  """The functions of QCustom3DItem."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCustom3DItem()
    self.other = QCustom3DItem()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCustom3DItem::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCustom3DItem.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCustom3DItem.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCustom3DItem.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCustom3DItem.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCustom3DItem::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_mesh_file(self) -> None:
    """What 'meshFile' answers."""
    one, other = self.one, self.other
    #  QString QCustom3DItem::meshFile() const
    self.assertAnswer(one.meshFile(), '')
    self.assertAnswer(other.meshFile(), '')

  def test_texture_file(self) -> None:
    """What 'textureFile' answers."""
    one, other = self.one, self.other
    #  QString QCustom3DItem::textureFile() const
    self.assertAnswer(one.textureFile(), '')
    self.assertAnswer(other.textureFile(), '')

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QVector3D QCustom3DItem::position() const
    self.assertAnswer(one.position(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.position(), QVector3D(0.0, 0.0, 0.0))

  def test_is_position_absolute(self) -> None:
    """What 'isPositionAbsolute' answers."""
    one, other = self.one, self.other
    #  bool QCustom3DItem::isPositionAbsolute() const
    self.assertAnswer(one.isPositionAbsolute(), False)
    self.assertAnswer(other.isPositionAbsolute(), False)

  def test_scaling(self) -> None:
    """What 'scaling' answers."""
    one, other = self.one, self.other
    #  QVector3D QCustom3DItem::scaling() const
    self.assertAnswer(one.scaling(), QVector3D(0.1, 0.1, 0.1))
    self.assertAnswer(other.scaling(), QVector3D(0.1, 0.1, 0.1))

  def test_is_scaling_absolute(self) -> None:
    """What 'isScalingAbsolute' answers."""
    one, other = self.one, self.other
    #  bool QCustom3DItem::isScalingAbsolute() const
    self.assertAnswer(one.isScalingAbsolute(), True)
    self.assertAnswer(other.isScalingAbsolute(), True)

  def test_is_visible(self) -> None:
    """What 'isVisible' answers."""
    one, other = self.one, self.other
    #  bool QCustom3DItem::isVisible() const
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(other.isVisible(), True)

  def test_is_shadow_casting(self) -> None:
    """What 'isShadowCasting' answers."""
    one, other = self.one, self.other
    #  bool QCustom3DItem::isShadowCasting() const
    self.assertAnswer(one.isShadowCasting(), True)
    self.assertAnswer(other.isShadowCasting(), True)

  def test_set_mesh_file(self) -> None:
    """What 'setMeshFile' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::setMeshFile(const QString &meshFile)
    one.setMeshFile('Hello World')
    other.setMeshFile('abcdefgh')

  def test_set_texture_file(self) -> None:
    """What 'setTextureFile' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::setTextureFile(const QString &textureFile)
    one.setTextureFile('Hello World')
    self.assertAnswer(one.textureFile(), 'Hello World')
    other.setTextureFile('abcdefgh')
    self.assertAnswer(other.textureFile(), 'abcdefgh')

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::setPosition(QVector3D position)
    one.setPosition(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.position(), QVector3D(1.5, -2.0, 0.5))
    other.setPosition(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.position(), QVector3D(0.25, 3.0, 1.0))

  def test_set_position_absolute(self) -> None:
    """What 'setPositionAbsolute' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::setPositionAbsolute(bool positionAbsolute)
    one.setPositionAbsolute(True)
    self.assertAnswer(one.isPositionAbsolute(), True)
    other.setPositionAbsolute(False)

  def test_set_scaling(self) -> None:
    """What 'setScaling' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::setScaling(QVector3D scaling)
    one.setScaling(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.scaling(), QVector3D(1.5, -2.0, 0.5))
    other.setScaling(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.scaling(), QVector3D(0.25, 3.0, 1.0))

  def test_set_scaling_absolute(self) -> None:
    """What 'setScalingAbsolute' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::setScalingAbsolute(bool scalingAbsolute)
    one.setScalingAbsolute(True)
    other.setScalingAbsolute(False)
    self.assertAnswer(other.isScalingAbsolute(), False)

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::setRotation(const QQuaternion &rotation)
    one.setRotation(QQuaternion(0.5, 0.5, -0.5, 0.5))
    other.setRotation(QQuaternion(1.0, 0.25, 2.0, -0.75))

  def test_set_rotation_absolute(self) -> None:
    """What 'setRotationAbsolute' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::setRotationAbsolute(bool rotationAbsolute)
    one.setRotationAbsolute(True)
    self.assertAnswer(one.isRotationAbsolute(), True)
    other.setRotationAbsolute(False)

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::setVisible(bool visible)
    one.setVisible(True)
    other.setVisible(False)
    self.assertAnswer(other.isVisible(), False)

  def test_set_shadow_casting(self) -> None:
    """What 'setShadowCasting' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::setShadowCasting(bool enabled)
    one.setShadowCasting(True)
    other.setShadowCasting(False)
    self.assertAnswer(other.isShadowCasting(), False)

  def test_set_rotation_axis_and_angle(self) -> None:
    """What 'setRotationAxisAndAngle' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::setRotationAxisAndAngle(QVector3D axis, float
    #      angle)
    one.setRotationAxisAndAngle(QVector3D(1.5, -2.0, 0.5), 1.5)
    other.setRotationAxisAndAngle(QVector3D(0.25, 3.0, 1.0), 0.25)

  def test_set_texture_image(self) -> None:
    """What 'setTextureImage' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::setTextureImage(const QImage &textureImage)
    one.setTextureImage(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setTextureImage(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_made(self) -> None:
    """What a new QCustom3DItem answers."""
    #  QCustom3DItem::QCustom3DItem(QObject *parent)
    parent = QObject()
    made = QCustom3DItem(parent)
    parent2 = QObject()
    made = QCustom3DItem(parent2)
    made = QCustom3DItem()
    #  QCustom3DItem::QCustom3DItem(const QString &meshFile, QVector3D
    #      position, QVector3D scaling, const QQuaternion &rotation, const
    #      QImage &texture, QObject *parent)
    parent3 = QObject()
    made = QCustom3DItem(
        'Hello World',
        QVector3D(1.5, -2.0, 0.5),
        QVector3D(0.25, 3.0, 1.0),
        QQuaternion(0.5, 0.5, -0.5, 0.5),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        parent3)
    self.assertAnswer(made.meshFile(), 'Hello World')
    self.assertAnswer(made.position(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(made.scaling(), QVector3D(0.25, 3.0, 1.0))
    parent4 = QObject()
    made = QCustom3DItem(
        'abcdefgh',
        QVector3D(0.25, 3.0, 1.0),
        QVector3D(4.0, 0.5, -1.5),
        QQuaternion(1.0, 0.25, 2.0, -0.75),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),
        parent4)
    self.assertAnswer(made.meshFile(), 'abcdefgh')
    self.assertAnswer(made.position(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(made.scaling(), QVector3D(4.0, 0.5, -1.5))
    made = QCustom3DItem(
        'Hello World',
        QVector3D(1.5, -2.0, 0.5),
        QVector3D(0.25, 3.0, 1.0),
        QQuaternion(0.5, 0.5, -0.5, 0.5),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(made.meshFile(), 'Hello World')
    self.assertAnswer(made.position(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(made.scaling(), QVector3D(0.25, 3.0, 1.0))

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  QQuaternion QCustom3DItem::rotation()
    self.assertAnswer(one.rotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.rotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))

  def test_mesh_file_changed(self) -> None:
    """What 'meshFileChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::meshFileChanged(const QString &meshFile)
    self.assertEmits(one.meshFileChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.meshFileChanged, ('abcdefgh',), ('abcdefgh',))

  def test_texture_file_changed(self) -> None:
    """What 'textureFileChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::textureFileChanged(const QString &textureFile)
    self.assertEmits(
        one.textureFileChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.textureFileChanged, ('abcdefgh',), ('abcdefgh',))

  def test_position_changed(self) -> None:
    """What 'positionChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::positionChanged(QVector3D position)
    self.assertEmits(
        one.positionChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.positionChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_position_absolute_changed(self) -> None:
    """What 'positionAbsoluteChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::positionAbsoluteChanged(bool positionAbsolute)
    self.assertEmits(one.positionAbsoluteChanged, (True,), (True,))
    self.assertEmits(other.positionAbsoluteChanged, (False,), (False,))

  def test_scaling_changed(self) -> None:
    """What 'scalingChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::scalingChanged(QVector3D scaling)
    self.assertEmits(
        one.scalingChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.scalingChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_rotation_changed(self) -> None:
    """What 'rotationChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::rotationChanged(const QQuaternion &rotation)
    self.assertEmits(
        one.rotationChanged,
        (QQuaternion(0.5, 0.5, -0.5, 0.5),),
        (QQuaternion(0.5, 0.5, -0.5, 0.5),))
    self.assertEmits(
        other.rotationChanged,
        (QQuaternion(1.0, 0.25, 2.0, -0.75),),
        (QQuaternion(1.0, 0.25, 2.0, -0.75),))

  def test_rotation_absolute_changed(self) -> None:
    """What 'rotationAbsoluteChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::rotationAbsoluteChanged(bool newRotationAbsolute)
    self.assertEmits(one.rotationAbsoluteChanged, (True,), (True,))
    self.assertEmits(other.rotationAbsoluteChanged, (False,), (False,))

  def test_visible_changed(self) -> None:
    """What 'visibleChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::visibleChanged(bool visible)
    self.assertEmits(one.visibleChanged, (True,), (True,))
    self.assertEmits(other.visibleChanged, (False,), (False,))

  def test_shadow_casting_changed(self) -> None:
    """What 'shadowCastingChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::shadowCastingChanged(bool shadowCasting)
    self.assertEmits(one.shadowCastingChanged, (True,), (True,))
    self.assertEmits(other.shadowCastingChanged, (False,), (False,))

  def test_scaling_absolute_changed(self) -> None:
    """What 'scalingAbsoluteChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::scalingAbsoluteChanged(bool scalingAbsolute)
    self.assertEmits(one.scalingAbsoluteChanged, (True,), (True,))
    self.assertEmits(other.scalingAbsoluteChanged, (False,), (False,))

  def test_need_update(self) -> None:
    """What 'needUpdate' answers."""
    one, other = self.one, self.other
    #  void QCustom3DItem::needUpdate()
    self.assertEmits(one.needUpdate, (), ())
    self.assertEmits(other.needUpdate, (), ())
