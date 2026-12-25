"""
TestQJoint asks each function of QJoint what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QJoint, QNode
from cutienator.QtGui import QGuiApplication, QMatrix4x4, QQuaternion
from cutienator.QtGui import QVector3D

from tests.charon_test import CharonTest


class TestQJoint(CharonTest):
  """The functions of QJoint."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJoint()
    self.other = QJoint()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DCore::QJoint::tr(const char *s, const char *c, int n)
    self.assertAnswer(QJoint.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QJoint.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QJoint.tr('Hello World'), 'Hello World')
    self.assertAnswer(QJoint.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DCore::QJoint::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_scale(self) -> None:
    """What 'scale' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DCore::QJoint::scale() const
    self.assertAnswer(one.scale(), QVector3D(1.0, 1.0, 1.0))
    self.assertAnswer(other.scale(), QVector3D(1.0, 1.0, 1.0))

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  QQuaternion Qt3DCore::QJoint::rotation() const
    self.assertAnswer(one.rotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.rotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))

  def test_translation(self) -> None:
    """What 'translation' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DCore::QJoint::translation() const
    self.assertAnswer(one.translation(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.translation(), QVector3D(0.0, 0.0, 0.0))

  def test_inverse_bind_matrix(self) -> None:
    """What 'inverseBindMatrix' answers."""
    one, other = self.one, self.other
    #  QMatrix4x4 Qt3DCore::QJoint::inverseBindMatrix() const
    self.assertAnswer(
        one.inverseBindMatrix(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(
        other.inverseBindMatrix(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_rotation_x(self) -> None:
    """What 'rotationX' answers."""
    one, other = self.one, self.other
    #  float Qt3DCore::QJoint::rotationX() const
    self.assertAnswer(one.rotationX(), 0.0)
    self.assertAnswer(other.rotationX(), 0.0)

  def test_rotation_y(self) -> None:
    """What 'rotationY' answers."""
    one, other = self.one, self.other
    #  float Qt3DCore::QJoint::rotationY() const
    self.assertAnswer(one.rotationY(), 0.0)
    self.assertAnswer(other.rotationY(), 0.0)

  def test_rotation_z(self) -> None:
    """What 'rotationZ' answers."""
    one, other = self.one, self.other
    #  float Qt3DCore::QJoint::rotationZ() const
    self.assertAnswer(one.rotationZ(), 0.0)
    self.assertAnswer(other.rotationZ(), 0.0)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString Qt3DCore::QJoint::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_child_joints(self) -> None:
    """What 'childJoints' answers."""
    one, other = self.one, self.other
    #  QList<QJoint *> Qt3DCore::QJoint::childJoints() const
    self.assertEqual(len(one.childJoints()), 0)
    self.assertEqual(len(other.childJoints()), 0)

  def test_set_scale(self) -> None:
    """What 'setScale' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::setScale(const QVector3D &scale)
    one.setScale(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.scale(), QVector3D(1.5, -2.0, 0.5))
    other.setScale(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.scale(), QVector3D(0.25, 3.0, 1.0))

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::setRotation(const QQuaternion &rotation)
    one.setRotation(QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(one.rotation(), QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(one.rotationX(), 90.0)
    self.assertAnswer(one.rotationY(), -90.0)
    other.setRotation(QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(other.rotation(), QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(other.rotationX(), 38.478599548339844)
    self.assertAnswer(other.rotationY(), 124.59229278564453)
    self.assertAnswer(other.rotationZ(), -6.519802570343018)

  def test_set_translation(self) -> None:
    """What 'setTranslation' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::setTranslation(const QVector3D &translation)
    one.setTranslation(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.translation(), QVector3D(1.5, -2.0, 0.5))
    other.setTranslation(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.translation(), QVector3D(0.25, 3.0, 1.0))

  def test_set_inverse_bind_matrix(self) -> None:
    """What 'setInverseBindMatrix' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::setInverseBindMatrix(const QMatrix4x4
    #      &inverseBindMatrix)
    one.setInverseBindMatrix(
        QMatrix4x4(
            1.0,
            0.5,
            0.0,
            2.0,
            0.0,
            2.0,
            0.25,
            1.0,
            0.0,
            0.0,
            1.5,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(
        one.inverseBindMatrix(),
        QMatrix4x4(
            1.0,
            0.5,
            0.0,
            2.0,
            0.0,
            2.0,
            0.25,
            1.0,
            0.0,
            0.0,
            1.5,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.setInverseBindMatrix(
        QMatrix4x4(
            0.5,
            0.0,
            1.0,
            0.0,
            0.0,
            1.0,
            0.0,
            -2.0,
            -1.0,
            0.0,
            0.5,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(
        other.inverseBindMatrix(),
        QMatrix4x4(
            0.5,
            0.0,
            1.0,
            0.0,
            0.0,
            1.0,
            0.0,
            -2.0,
            -1.0,
            0.0,
            0.5,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_set_rotation_x(self) -> None:
    """What 'setRotationX' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::setRotationX(float rotationX)
    one.setRotationX(1.5)
    self.assertAnswer(
        one.rotation(), QQuaternion(0.99991435, 0.013089596, 0.0, 0.0))
    self.assertAnswer(one.rotationX(), 1.5)
    other.setRotationX(0.25)
    self.assertAnswer(
        other.rotation(), QQuaternion(0.9999976, 0.00218166, 0.0, 0.0))
    self.assertAnswer(other.rotationX(), 0.2500000298023224)

  def test_set_rotation_y(self) -> None:
    """What 'setRotationY' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::setRotationY(float rotationY)
    one.setRotationY(1.5)
    self.assertAnswer(
        one.rotation(), QQuaternion(0.99991435, 0.0, 0.013089596, 0.0))
    self.assertAnswer(one.rotationX(), -0.0)
    self.assertAnswer(one.rotationY(), 1.5)
    other.setRotationY(0.25)
    self.assertAnswer(
        other.rotation(), QQuaternion(0.9999976, 0.0, 0.00218166, 0.0))
    self.assertAnswer(other.rotationX(), -0.0)
    self.assertAnswer(other.rotationY(), 0.2500000298023224)

  def test_set_rotation_z(self) -> None:
    """What 'setRotationZ' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::setRotationZ(float rotationZ)
    one.setRotationZ(1.5)
    self.assertAnswer(
        one.rotation(), QQuaternion(0.99991435, 0.0, 0.0, 0.013089596))
    self.assertAnswer(one.rotationX(), -0.0)
    self.assertAnswer(one.rotationZ(), 1.5)
    other.setRotationZ(0.25)
    self.assertAnswer(
        other.rotation(), QQuaternion(0.9999976, 0.0, 0.0, 0.00218166))
    self.assertAnswer(other.rotationX(), -0.0)
    self.assertAnswer(other.rotationZ(), 0.2500000298023224)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_to_identity(self) -> None:
    """What 'setToIdentity' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::setToIdentity()
    one.setToIdentity()
    other.setToIdentity()

  def test_made(self) -> None:
    """What a new QJoint answers."""
    #  Qt3DCore::QJoint::QJoint(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QJoint(parent)
    parent2 = QNode()
    made = QJoint(parent2)
    made = QJoint()

  def test_add_child_joint(self) -> None:
    """What 'addChildJoint' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::addChildJoint(QJoint *joint)
    joint = QJoint()
    one.addChildJoint(joint)
    self.assertEqual(len(one.childJoints()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    joint2 = QJoint()
    other.addChildJoint(joint2)
    self.assertEqual(len(other.childJoints()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_child_joint(self) -> None:
    """What 'removeChildJoint' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::removeChildJoint(QJoint *joint)
    joint = QJoint()
    one.removeChildJoint(joint)
    joint2 = QJoint()
    other.removeChildJoint(joint2)

  def test_scale_changed(self) -> None:
    """What 'scaleChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::scaleChanged(const QVector3D &scale)
    self.assertEmits(
        one.scaleChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.scaleChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_rotation_changed(self) -> None:
    """What 'rotationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::rotationChanged(const QQuaternion &rotation)
    self.assertEmits(
        one.rotationChanged,
        (QQuaternion(0.5, 0.5, -0.5, 0.5),),
        (QQuaternion(0.5, 0.5, -0.5, 0.5),))
    self.assertEmits(
        other.rotationChanged,
        (QQuaternion(1.0, 0.25, 2.0, -0.75),),
        (QQuaternion(1.0, 0.25, 2.0, -0.75),))

  def test_translation_changed(self) -> None:
    """What 'translationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::translationChanged(const QVector3D
    #      &translation)
    self.assertEmits(
        one.translationChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.translationChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_inverse_bind_matrix_changed(self) -> None:
    """What 'inverseBindMatrixChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::inverseBindMatrixChanged(const QMatrix4x4
    #      &inverseBindMatrix)
    self.assertEmits(
        one.inverseBindMatrixChanged,
        (
            QMatrix4x4(
                1.0,
                0.5,
                0.0,
                2.0,
                0.0,
                2.0,
                0.25,
                1.0,
                0.0,
                0.0,
                1.5,
                3.0,
                0.0,
                0.0,
                0.0,
                1.0),),
        (
            QMatrix4x4(
                1.0,
                0.5,
                0.0,
                2.0,
                0.0,
                2.0,
                0.25,
                1.0,
                0.0,
                0.0,
                1.5,
                3.0,
                0.0,
                0.0,
                0.0,
                1.0),))
    self.assertEmits(
        other.inverseBindMatrixChanged,
        (
            QMatrix4x4(
                0.5,
                0.0,
                1.0,
                0.0,
                0.0,
                1.0,
                0.0,
                -2.0,
                -1.0,
                0.0,
                0.5,
                4.0,
                0.0,
                0.0,
                0.0,
                1.0),),
        (
            QMatrix4x4(
                0.5,
                0.0,
                1.0,
                0.0,
                0.0,
                1.0,
                0.0,
                -2.0,
                -1.0,
                0.0,
                0.5,
                4.0,
                0.0,
                0.0,
                0.0,
                1.0),))

  def test_rotation_xchanged(self) -> None:
    """What 'rotationXChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::rotationXChanged(float rotationX)
    self.assertEmits(one.rotationXChanged, (1.5,), (1.5,))
    self.assertEmits(other.rotationXChanged, (0.25,), (0.25,))

  def test_rotation_ychanged(self) -> None:
    """What 'rotationYChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::rotationYChanged(float rotationY)
    self.assertEmits(one.rotationYChanged, (1.5,), (1.5,))
    self.assertEmits(other.rotationYChanged, (0.25,), (0.25,))

  def test_rotation_zchanged(self) -> None:
    """What 'rotationZChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::rotationZChanged(float rotationZ)
    self.assertEmits(one.rotationZChanged, (1.5,), (1.5,))
    self.assertEmits(other.rotationZChanged, (0.25,), (0.25,))

  def test_name_changed(self) -> None:
    """What 'nameChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QJoint::nameChanged(const QString &name)
    self.assertEmits(one.nameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.nameChanged, ('abcdefgh',), ('abcdefgh',))
